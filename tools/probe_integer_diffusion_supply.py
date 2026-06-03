"""Rank integer near-return windows against word-diffusion baselines."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from pathlib import Path
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_floor_cokernel import parse_row, sampled_fixed_row_words
from tools.probe_hercher_affine_pressure import HercherAffineRecord, record_for_word
from tools.probe_knight_near_frontier import percentile_leq
from tools.rescore_integer_near_cycle_frontiers import (
    RescoredWindow,
    parse_saved_records,
    rescore_record,
)


@dataclass(frozen=True)
class RankedIntegerDiffusionWindow:
    """One integer near-return window ranked against fixed-row word baselines."""

    source: Path
    window: RescoredWindow
    record: HercherAffineRecord
    baseline_count: int
    peer_count: int
    effective_percentile: float
    top_share_percentile: float
    local_load_percentile: float
    spread_percentile: float
    pressure_percentile: float
    peer_effective_percentile: float | None
    peer_top_share_percentile: float | None
    peer_local_load_percentile: float | None
    peer_spread_percentile: float | None
    peer_pressure_percentile: float | None


def discover_paths(paths: tuple[Path, ...]) -> tuple[Path, ...]:
    """Expand files and directories into markdown report paths."""
    discovered = []
    for path in paths:
        if path.is_dir():
            discovered.extend(sorted(path.glob("*.md")))
        elif path.exists():
            discovered.append(path)
    return tuple(discovered)


def discover_windows(paths: tuple[Path, ...]) -> tuple[tuple[Path, RescoredWindow], ...]:
    """Return positive-denominator integer windows from saved reports."""
    windows = []
    for path in discover_paths(paths):
        for saved in parse_saved_records(path):
            window = rescore_record(saved)
            if window is not None:
                windows.append((path, window))
    return tuple(windows)


def baseline_records(
    row: tuple[int, int],
    *,
    samples: int,
    seed: int,
) -> tuple[HercherAffineRecord, ...]:
    """Return sampled fixed-row local-affine records."""
    rng = random.Random(seed)
    length, odd_steps = row
    seen = set()
    records = []
    for word in sampled_fixed_row_words(length, odd_steps, samples=samples, rng=rng):
        record = record_for_word(word)
        if record.word in seen:
            continue
        seen.add(record.word)
        records.append(record)
    return tuple(records)


def peer_records(
    baseline: tuple[HercherAffineRecord, ...],
    record: HercherAffineRecord,
    *,
    m_radius: int,
    run_radius: int,
) -> tuple[HercherAffineRecord, ...]:
    """Return baseline words with similar local-minimum and max-run profile."""
    return tuple(
        item
        for item in baseline
        if abs(item.local_minima - record.local_minima) <= m_radius
        and abs(item.max_one_run - record.max_one_run) <= run_radius
        and abs(item.max_zero_run - record.max_zero_run) <= run_radius
    )


def rank_value(records: tuple[HercherAffineRecord, ...], field: str, value: float) -> float:
    """Return empirical percentile for a record field."""
    return percentile_leq(tuple(sorted(float(getattr(item, field)) for item in records)), value)


def optional_rank(
    records: tuple[HercherAffineRecord, ...],
    field: str,
    value: float,
) -> float | None:
    """Return empirical percentile or None for an empty peer baseline."""
    if not records:
        return None
    return rank_value(records, field, value)


def rank_windows(
    windows: tuple[tuple[Path, RescoredWindow], ...],
    *,
    samples: int,
    seed: int,
    row_filter: tuple[int, int] | None,
    m_radius: int,
    run_radius: int,
) -> tuple[RankedIntegerDiffusionWindow, ...]:
    """Rank saved integer windows against row and peer word baselines."""
    baseline_by_row: dict[tuple[int, int], tuple[HercherAffineRecord, ...]] = {}
    ranked = []
    for source, window in windows:
        if row_filter is not None and window.row != row_filter:
            continue
        record = record_for_word(window.word)
        baseline = baseline_by_row.setdefault(
            window.row,
            baseline_records(window.row, samples=samples, seed=seed),
        )
        peers = peer_records(
            baseline,
            record,
            m_radius=m_radius,
            run_radius=run_radius,
        )
        ranked.append(
            RankedIntegerDiffusionWindow(
                source=source,
                window=window,
                record=record,
                baseline_count=len(baseline),
                peer_count=len(peers),
                effective_percentile=rank_value(
                    baseline,
                    "forcing_effective_ratio",
                    record.forcing_effective_ratio,
                ),
                top_share_percentile=rank_value(
                    baseline,
                    "forcing_top_share",
                    record.forcing_top_share,
                ),
                local_load_percentile=rank_value(
                    baseline,
                    "local_minimum_load",
                    record.local_minimum_load,
                ),
                spread_percentile=rank_value(
                    baseline,
                    "local_profile_spread",
                    record.local_profile_spread,
                ),
                pressure_percentile=rank_value(
                    baseline,
                    "additive_pressure",
                    record.additive_pressure,
                ),
                peer_effective_percentile=optional_rank(
                    peers,
                    "forcing_effective_ratio",
                    record.forcing_effective_ratio,
                ),
                peer_top_share_percentile=optional_rank(
                    peers,
                    "forcing_top_share",
                    record.forcing_top_share,
                ),
                peer_local_load_percentile=optional_rank(
                    peers,
                    "local_minimum_load",
                    record.local_minimum_load,
                ),
                peer_spread_percentile=optional_rank(
                    peers,
                    "local_profile_spread",
                    record.local_profile_spread,
                ),
                peer_pressure_percentile=optional_rank(
                    peers,
                    "additive_pressure",
                    record.additive_pressure,
                ),
            )
        )
    return tuple(ranked)


def range_text(values: Iterable[float | int | None], *, digits: int = 3) -> str:
    """Return min/median/max text, skipping missing values."""
    ordered = sorted(float(value) for value in values if value is not None)
    if not ordered:
        return "-"
    return f"{ordered[0]:.{digits}f}/{median(ordered):.{digits}f}/{ordered[-1]:.{digits}f}"


def source_text(path: Path) -> str:
    """Return compact source text."""
    return path.as_posix().removeprefix("tmp/integer_near_cycles/")


def print_report(ranked: tuple[RankedIntegerDiffusionWindow, ...], *, top: int) -> None:
    """Print markdown report."""
    print("# Integer Trajectory Diffusion Supply Probe")
    print()
    print(
        "| source | row | windows | baseline | peers | E/m pct | top pct | "
        "load pct | spread pct | pressure pct | peer E/m | peer top | "
        "peer load | peer spread | peer pressure |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    grouped: dict[tuple[Path, tuple[int, int]], list[RankedIntegerDiffusionWindow]] = {}
    for item in ranked:
        grouped.setdefault((item.source, item.window.row), []).append(item)
    for (source, row), items in sorted(
        grouped.items(),
        key=lambda pair: (str(pair[0][0]), pair[0][1]),
    ):
        print(
            f"| `{source_text(source)}` | ({row[0]},{row[1]}) | {len(items)} | "
            f"{range_text((item.baseline_count for item in items), digits=0)} | "
            f"{range_text((item.peer_count for item in items), digits=0)} | "
            f"{range_text((item.effective_percentile for item in items))} | "
            f"{range_text((item.top_share_percentile for item in items))} | "
            f"{range_text((item.local_load_percentile for item in items))} | "
            f"{range_text((item.spread_percentile for item in items))} | "
            f"{range_text((item.pressure_percentile for item in items))} | "
            f"{range_text((item.peer_effective_percentile for item in items))} | "
            f"{range_text((item.peer_top_share_percentile for item in items))} | "
            f"{range_text((item.peer_local_load_percentile for item in items))} | "
            f"{range_text((item.peer_spread_percentile for item in items))} | "
            f"{range_text((item.peer_pressure_percentile for item in items))} |"
        )

    if not ranked:
        return
    print()
    print("## Lowest-Diffusion Integer Windows")
    print()
    print(
        "| rank | source | row | E/m | top | load | spread | pressure | "
        "E/m pct | peer E/m | m | max runs | gap | word |"
    )
    print("|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|")
    for index, item in enumerate(
        sorted(ranked, key=lambda ranked_item: ranked_item.record.forcing_effective_ratio)[:top],
        start=1,
    ):
        word = "".join(str(bit) for bit in item.record.word)
        peer_effective = (
            "-"
            if item.peer_effective_percentile is None
            else f"{item.peer_effective_percentile:.3f}"
        )
        print(
            f"| {index} | `{source_text(item.source)}` | "
            f"({item.window.row[0]},{item.window.row[1]}) | "
            f"{item.record.forcing_effective_ratio:.3f} | "
            f"{item.record.forcing_top_share:.3f} | "
            f"{item.record.local_minimum_load:.3f} | "
            f"{item.record.local_profile_spread:.3f} | "
            f"{item.record.additive_pressure:.3f} | "
            f"{item.effective_percentile:.3f} | "
            f"{peer_effective} | "
            f"{item.record.local_minima} | "
            f"{item.record.max_one_run}/{item.record.max_zero_run} | "
            f"{item.window.relative_gap:.3g} | `{word}` |"
        )


def main() -> None:
    """Run the integer trajectory diffusion supply probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--samples", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=20260602)
    parser.add_argument("--row", type=parse_row)
    parser.add_argument("--m-radius", type=int, default=2)
    parser.add_argument("--run-radius", type=int, default=2)
    parser.add_argument("--top", type=int, default=12)
    args = parser.parse_args()

    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.m_radius < 0:
        raise SystemExit("--m-radius must be non-negative")
    if args.run_radius < 0:
        raise SystemExit("--run-radius must be non-negative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")

    ranked = rank_windows(
        discover_windows(tuple(args.paths)),
        samples=args.samples,
        seed=args.seed,
        row_filter=args.row,
        m_radius=args.m_radius,
        run_radius=args.run_radius,
    )
    if not ranked:
        raise SystemExit("no usable integer windows found")
    print_report(ranked, top=args.top)


if __name__ == "__main__":
    main()
