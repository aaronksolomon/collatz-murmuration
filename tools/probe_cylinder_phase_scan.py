"""Scan fixed-row words for cylinder phase versus word quality."""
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
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import one_count, parity_vector_to_int, uniform_ab_parity_vector
from tools.cylinder_phase_observables import (
    PhaseMetrics,
    best_entry_root,
    best_phase_root,
    best_return_root,
    format_float,
    phase_metrics_for_roots,
)
from tools.probe_supply_green_frontier import green_features
from tools.probe_symbolic_floor_structure import random_fixed_row_word
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word, random_swaps
from tools.supply_cross_domain_survey import mass_displacement
from tools.survey_integer_near_cycles import parse_row
from tools.tailored_trace_reverse_probe import read_forward_csv, word_from_text, word_to_text


@dataclass(frozen=True)
class WordSource:
    """One generated or imported row word."""

    source: str
    group: str
    row: tuple[int, int]
    word: tuple[int, ...]
    actual_start_bits: float | None = None
    actual_return_bits: float | None = None


@dataclass(frozen=True)
class PhaseRecord:
    """One word scored by geometry and cylinder phase."""

    source: str
    group: str
    row: tuple[int, int]
    word: tuple[int, ...]
    floor_ratio: float
    green_floor_loss_bits: float
    mass_delay: float
    mass_l1: float
    mass_linf: float
    minimum_root: int
    best_phase: PhaseMetrics
    best_entry: PhaseMetrics
    best_return: PhaseMetrics
    actual_start_bits: float | None
    actual_return_bits: float | None

    @property
    def word_int(self) -> int:
        """Return fixed-width word encoding."""
        return parity_vector_to_int(self.word)

    @property
    def relative_fixed_gap_bits(self) -> float:
        """Return log2(|x - x*| / x*) at the best-phase root."""
        return self.best_phase.fixed_gap_bits - self.best_phase.fixed_point_bits


@dataclass(frozen=True)
class PhaseSummary:
    """Aggregate phase scan summary."""

    row: tuple[int, int]
    group: str
    total: int
    floor: tuple[float, float, float]
    phase: tuple[float, float, float]
    entry: tuple[float, float, float, float]
    entry_excess: tuple[float, float, float]
    returns: tuple[float, float, float]
    joint_hits: int


def generated_sources(
    row: tuple[int, int],
    *,
    swap_depths: tuple[int, ...],
    samples_per_depth: int,
    random_samples: int,
    rng: random.Random,
) -> Iterable[WordSource]:
    """Yield AB, AB-local, and random fixed-row controls."""
    ab_word = uniform_ab_parity_vector(*row)
    yield WordSource("ab", "ab", row, ab_word)
    for depth in swap_depths:
        for word in random_swaps(ab_word, depth=depth, samples=samples_per_depth, rng=rng):
            yield WordSource(f"swap-{depth}", "ab-local", row, word)
    for _ in range(random_samples):
        yield WordSource("random-row", "random", row, random_fixed_row_word(row, rng))


def read_word_csv(path: Path) -> tuple[WordSource, ...]:
    """Read word rows from any CSV with length/odd_steps/word columns."""
    sources = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            text = row.get("word", "")
            if not text:
                continue
            word = word_from_text(text.strip())
            target = (int(row["length"]), int(row["odd_steps"]))
            if len(word) != target[0] or one_count(word) != target[1]:
                continue
            group = row.get("group") or row.get("set") or "csv"
            source = row.get("source") or path.stem
            sources.append(WordSource(f"csv:{path.stem}:{source}", group, target, word))
    return tuple(sources)


def supplied_sources(path: Path) -> tuple[WordSource, ...]:
    """Read forward-supplied row words."""
    sources = []
    for candidate in read_forward_csv(path):
        sources.append(
            WordSource(
                source=f"supplied:{path.stem}",
                group="supplied",
                row=candidate.row,
                word=candidate.word,
                actual_start_bits=candidate.near_return.left_value.bit_length() - 1,
                actual_return_bits=candidate.return_bits,
            )
        )
    return tuple(sources)


def parse_depths(values: list[int] | None) -> tuple[int, ...]:
    """Return unique swap depths."""
    depths = tuple(dict.fromkeys(values or (1, 2, 4, 8)))
    if any(depth < 0 for depth in depths):
        raise SystemExit("--swap-depth must be nonnegative")
    return depths


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return float("nan")
    ordered = sorted(finite)
    return ordered[round(fraction * (len(ordered) - 1))]


def triple(values: tuple[float, ...]) -> tuple[float, float, float]:
    """Return q50/q90/top over finite values."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"))
    return median(finite), quantile(finite, 0.9), max(finite)


def entry_quad(values: tuple[float, ...]) -> tuple[float, float, float, float]:
    """Return min/q10/q50/q90 entry bits."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"), float("nan"))
    return min(finite), quantile(finite, 0.1), median(finite), quantile(finite, 0.9)


def score_source(
    source: WordSource,
    *,
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    ab_profile,
    floor_value: int,
    root_mode: str,
) -> PhaseRecord | None:
    """Score one word source."""
    recovery = profile_word(source.word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    preferred_root = recovery.minimum_root if root_mode == "minimum" else 0
    phase_root_mode = "all" if root_mode == "all" else "preferred"
    metrics = phase_metrics_for_roots(
        source.word,
        floor_value=floor_value,
        root_mode=phase_root_mode,
        preferred_root=preferred_root,
    )
    phase = best_phase_root(metrics)
    entry = best_entry_root(metrics)
    returns = best_return_root(metrics)
    if phase is None or entry is None or returns is None:
        return None
    displacement = mass_displacement(recovery, ab_prefixes=ab_prefixes, ab_weight=ab_weight)
    green_loss, _active_loss, _min_defect, _well_distance, _well_fraction = green_features(
        source.word,
        ab_profile=ab_profile,
    )
    return PhaseRecord(
        source=source.source,
        group=source.group,
        row=source.row,
        word=source.word,
        floor_ratio=minimum_reciprocal_prefix_weight(source.word) / ab_weight,
        green_floor_loss_bits=green_loss,
        mass_delay=displacement.delay_area,
        mass_l1=displacement.l1_area,
        mass_linf=displacement.linf,
        minimum_root=recovery.minimum_root,
        best_phase=phase,
        best_entry=entry,
        best_return=returns,
        actual_start_bits=source.actual_start_bits,
        actual_return_bits=source.actual_return_bits,
    )


def scan_row(
    row: tuple[int, int],
    *,
    imported_sources: tuple[WordSource, ...],
    forward_sources: tuple[WordSource, ...],
    swap_depths: tuple[int, ...],
    samples_per_depth: int,
    random_samples: int,
    floor_bits: int,
    root_mode: str,
    progress_every: int,
    rng: random.Random,
) -> tuple[PhaseRecord, ...]:
    """Scan one row."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_profile = cyclic_cocycle_profile(ab_word)
    floor_value = 1 << floor_bits
    row_imports = tuple(source for source in imported_sources if source.row == row)
    row_forwards = tuple(source for source in forward_sources if source.row == row)
    sources = (
        *row_forwards,
        *row_imports,
        *generated_sources(
            row,
            swap_depths=swap_depths,
            samples_per_depth=samples_per_depth,
            random_samples=random_samples,
            rng=rng,
        ),
    )
    expected = len(row_forwards) + len(row_imports) + 1 + len(swap_depths) * samples_per_depth
    expected += random_samples
    records = []
    seen_words: set[tuple[str, int]] = set()
    started = time.monotonic()
    for seen, source in enumerate(sources, start=1):
        key = (source.group, parity_vector_to_int(source.word))
        if key in seen_words:
            continue
        seen_words.add(key)
        record = score_source(
            source,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
            ab_profile=ab_profile,
            floor_value=floor_value,
            root_mode=root_mode,
        )
        if record is not None:
            records.append(record)
        if progress_every and seen % progress_every == 0:
            elapsed = max(time.monotonic() - started, 1e-9)
            rate = seen / elapsed
            eta = (expected - seen) / rate if rate else float("inf")
            best_floor = max((item.floor_ratio for item in records), default=0.0)
            best_phase = max((item.best_phase.phase_bits for item in records), default=0.0)
            print(
                f"[progress row=({row[0]},{row[1]})] seen={seen}/{expected} "
                f"records={len(records)} best_floor={best_floor:.6f} "
                f"best_phase={best_phase:.3f} rate={rate:.1f}/s eta={eta / 60:.1f}m",
                file=sys.stderr,
                flush=True,
            )
    return tuple(records)


def passes_joint(
    record: PhaseRecord,
    *,
    min_floor: float,
    max_green_loss: float,
    max_delay: float,
    min_phase_bits: float,
    max_entry_bits: float,
) -> bool:
    """Return whether a record passes the phase-counterexample gate."""
    return (
        record.floor_ratio >= min_floor
        and record.green_floor_loss_bits <= max_green_loss
        and record.mass_delay <= max_delay
        and record.best_phase.phase_bits >= min_phase_bits
        and record.best_phase.entry_bits <= max_entry_bits
    )


def build_summaries(
    records: tuple[PhaseRecord, ...],
    *,
    min_floor: float,
    max_green_loss: float,
    max_delay: float,
    min_phase_bits: float,
    max_entry_bits: float,
) -> tuple[PhaseSummary, ...]:
    """Build per-row/group summaries."""
    summaries = []
    rows = tuple(sorted({record.row for record in records}))
    groups = tuple(
        group
        for group in ("supplied", "ab", "ab-local", "random", "csv")
        if any(record.group == group for record in records)
    )
    for row in rows:
        for group in groups:
            selected = tuple(
                record for record in records if record.row == row and record.group == group
            )
            if not selected:
                continue
            summaries.append(
                PhaseSummary(
                    row=row,
                    group=group,
                    total=len(selected),
                    floor=triple(tuple(record.floor_ratio for record in selected)),
                    phase=triple(tuple(record.best_phase.phase_bits for record in selected)),
                    entry=entry_quad(tuple(record.best_phase.entry_bits for record in selected)),
                    entry_excess=triple(
                        tuple(record.best_phase.entry_excess_bits for record in selected)
                    ),
                    returns=triple(tuple(record.best_phase.return_bits for record in selected)),
                    joint_hits=sum(
                        passes_joint(
                            record,
                            min_floor=min_floor,
                            max_green_loss=max_green_loss,
                            max_delay=max_delay,
                            min_phase_bits=min_phase_bits,
                            max_entry_bits=max_entry_bits,
                        )
                        for record in selected
                    ),
                )
            )
    return tuple(summaries)


def format_triple(values: tuple[float, float, float]) -> str:
    """Format q50/q90/top triples."""
    return "/".join(format_float(value) for value in values)


def format_entry(values: tuple[float, float, float, float]) -> str:
    """Format min/q10/q50/q90 entry quadruples."""
    return "/".join(format_float(value) for value in values)


def print_summary(summaries: tuple[PhaseSummary, ...]) -> None:
    """Print markdown summary."""
    print("# Cylinder Phase Scan")
    print()
    print(
        "| row | group | count | floor q50/q90/top | phase q50/q90/top | "
        "entry min/q10/q50/q90 | excess q50/q90/top | Q q50/q90/top | joint hits |"
    )
    print("|---:|---|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        print(
            f"| ({summary.row[0]},{summary.row[1]}) | `{summary.group}` | "
            f"{summary.total} | {format_triple(summary.floor)} | "
            f"{format_triple(summary.phase)} | {format_entry(summary.entry)} | "
            f"{format_triple(summary.entry_excess)} | {format_triple(summary.returns)} | "
            f"{summary.joint_hits} |"
        )


def print_top_records(records: tuple[PhaseRecord, ...], *, top: int) -> None:
    """Print strongest joint phase records."""
    ranked = sorted(
        records,
        key=lambda record: (
            record.floor_ratio,
            record.best_phase.phase_bits,
            -record.green_floor_loss_bits,
            -record.mass_delay,
            -record.best_phase.entry_bits,
        ),
        reverse=True,
    )[:top]
    print()
    print("## Top Joint Records")
    print()
    print(
        "| rank | row | group | source | floor | phase | entry | excess | Q | "
        "Green | delay | root | actual bits/Q |"
    )
    print("|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for rank, record in enumerate(ranked, start=1):
        actual = "-"
        if record.actual_start_bits is not None:
            actual_q = (
                "-"
                if record.actual_return_bits is None
                else format_float(record.actual_return_bits)
            )
            actual = f"{format_float(record.actual_start_bits)}/{actual_q}"
        print(
            f"| {rank} | ({record.row[0]},{record.row[1]}) | `{record.group}` | "
            f"`{record.source}` | {record.floor_ratio:.3f} | "
            f"{format_float(record.best_phase.phase_bits)} | "
            f"{format_float(record.best_phase.entry_bits)} | "
            f"{format_float(record.best_phase.entry_excess_bits)} | "
            f"{format_float(record.best_phase.return_bits)} | "
            f"{format_float(record.green_floor_loss_bits)} | "
            f"{format_float(record.mass_delay)} | {record.best_phase.root} | {actual} |"
        )


def write_record_csv(path: Path, records: tuple[PhaseRecord, ...], *, include_word: bool) -> None:
    """Write phase records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "source",
        "group",
        "word_int",
        "floor",
        "green_floor_loss_bits",
        "mass_delay",
        "mass_l1",
        "mass_linf",
        "minimum_root",
        "best_phase_root",
        "best_phase_bits",
        "best_phase_entry_bits",
        "best_phase_entry_excess_bits",
        "best_phase_return_bits",
        "best_phase_relative_fixed_gap_bits",
        "best_entry_root",
        "best_entry_bits",
        "best_entry_phase_bits",
        "best_entry_return_bits",
        "best_return_root",
        "best_return_bits",
        "best_return_phase_bits",
        "best_return_entry_bits",
        "actual_start_bits",
        "actual_return_bits",
    ]
    if include_word:
        fields.append("word")
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            row = [
                record.row[0],
                record.row[1],
                record.source,
                record.group,
                record.word_int,
                f"{record.floor_ratio:.17g}",
                f"{record.green_floor_loss_bits:.17g}",
                f"{record.mass_delay:.17g}",
                f"{record.mass_l1:.17g}",
                f"{record.mass_linf:.17g}",
                record.minimum_root,
                record.best_phase.root,
                f"{record.best_phase.phase_bits:.17g}",
                f"{record.best_phase.entry_bits:.17g}",
                f"{record.best_phase.entry_excess_bits:.17g}",
                f"{record.best_phase.return_bits:.17g}",
                f"{record.relative_fixed_gap_bits:.17g}",
                record.best_entry.root,
                f"{record.best_entry.entry_bits:.17g}",
                f"{record.best_entry.phase_bits:.17g}",
                f"{record.best_entry.return_bits:.17g}",
                record.best_return.root,
                f"{record.best_return.return_bits:.17g}",
                f"{record.best_return.phase_bits:.17g}",
                f"{record.best_return.entry_bits:.17g}",
                "" if record.actual_start_bits is None else f"{record.actual_start_bits:.17g}",
                "" if record.actual_return_bits is None else f"{record.actual_return_bits:.17g}",
            ]
            if include_word:
                row.append(word_to_text(record.word))
            writer.writerow(row)


def write_summary_csv(path: Path, summaries: tuple[PhaseSummary, ...]) -> None:
    """Write summaries."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "group",
        "total",
        "floor_q50",
        "floor_q90",
        "floor_top",
        "phase_q50",
        "phase_q90",
        "phase_top",
        "entry_min",
        "entry_q10",
        "entry_q50",
        "entry_q90",
        "entry_excess_q50",
        "entry_excess_q90",
        "entry_excess_top",
        "return_q50",
        "return_q90",
        "return_top",
        "joint_hits",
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
                    summary.total,
                    *[f"{value:.17g}" for value in summary.floor],
                    *[f"{value:.17g}" for value in summary.phase],
                    *[f"{value:.17g}" for value in summary.entry],
                    *[f"{value:.17g}" for value in summary.entry_excess],
                    *[f"{value:.17g}" for value in summary.returns],
                    summary.joint_hits,
                )
            )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI options."""
    if args.samples_per_depth < 0 or args.random_samples < 0:
        raise SystemExit("sample counts must be nonnegative")
    if args.floor_bits < 0:
        raise SystemExit("--floor-bits must be nonnegative")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--forward-csv", action="append", type=Path)
    parser.add_argument("--word-csv", action="append", type=Path)
    parser.add_argument("--swap-depth", action="append", type=int)
    parser.add_argument("--samples-per-depth", type=int, default=100)
    parser.add_argument("--random-samples", type=int, default=100)
    parser.add_argument("--floor-bits", type=int, default=0)
    parser.add_argument("--root-mode", choices=("all", "minimum", "raw"), default="minimum")
    parser.add_argument("--min-floor", type=float, default=0.2)
    parser.add_argument("--max-green-loss", type=float, default=3.5)
    parser.add_argument("--max-delay", type=float, default=0.4)
    parser.add_argument("--min-phase-bits", type=float, default=8.0)
    parser.add_argument("--max-entry-bits", type=float, default=128.0)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--seed", type=int, default=20260615)
    parser.add_argument("--record-csv", type=Path)
    parser.add_argument("--summary-csv", type=Path)
    parser.add_argument("--include-word", action="store_true")
    args = parser.parse_args()
    validate_args(args)

    imported_sources = tuple(
        source for path in args.word_csv or () for source in read_word_csv(path)
    )
    forward_sources = tuple(
        source for path in args.forward_csv or () for source in supplied_sources(path)
    )
    rng = random.Random(args.seed)
    records = tuple(
        record
        for row in args.row
        for record in scan_row(
            row,
            imported_sources=imported_sources,
            forward_sources=forward_sources,
            swap_depths=parse_depths(args.swap_depth),
            samples_per_depth=args.samples_per_depth,
            random_samples=args.random_samples,
            floor_bits=args.floor_bits,
            root_mode=args.root_mode,
            progress_every=args.progress_every,
            rng=rng,
        )
    )
    summaries = build_summaries(
        records,
        min_floor=args.min_floor,
        max_green_loss=args.max_green_loss,
        max_delay=args.max_delay,
        min_phase_bits=args.min_phase_bits,
        max_entry_bits=args.max_entry_bits,
    )
    print_summary(summaries)
    print_top_records(records, top=args.top)
    if args.record_csv is not None:
        write_record_csv(args.record_csv, records, include_word=args.include_word)
        print(f"\nwrote record CSV: {args.record_csv}")
    if args.summary_csv is not None:
        write_summary_csv(args.summary_csv, summaries)
        print(f"wrote summary CSV: {args.summary_csv}")


if __name__ == "__main__":
    main()
