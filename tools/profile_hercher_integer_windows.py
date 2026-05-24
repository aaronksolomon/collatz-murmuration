"""Profile saved integer near-return windows in Hercher-style coordinates."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from math import log2
from pathlib import Path
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import accelerated_integer_excursion
from collatz.cycles import affine_for_parity_vector, boundary_run_pairs, cycle_denominator
from collatz.hercher_analysis import normalized_odd_reciprocal_load
from tools.rescore_integer_near_cycle_frontiers import (
    RescoredWindow,
    parse_saved_records,
    rescore_record,
)


@dataclass(frozen=True)
class WindowHercherProfile:
    """One integer near-return window in Hercher-adjacent coordinates."""

    window: RescoredWindow
    local_minima: int
    max_one_run: int
    max_zero_run: int
    actual_odd_reciprocal_sum: Fraction
    actual_normalized_odd_load: Fraction
    rational_normalized_odd_load: Fraction
    residual: int
    residual_bits: int
    residual_density_bits: float
    return_bits: float

    @property
    def row(self) -> tuple[int, int]:
        """Return `(length, odd_steps)`."""
        return self.window.row


@dataclass(frozen=True)
class HercherCohortSummary:
    """Aggregate Hercher-coordinate profile for one report-row cohort."""

    source: Path
    row: tuple[int, int]
    profiles: tuple[WindowHercherProfile, ...]


def replay_values(window: RescoredWindow) -> tuple[int, ...]:
    """Replay one saved window and return endpoint-inclusive values."""
    saved = window.saved
    values, _ = accelerated_integer_excursion(
        saved.seed,
        max_steps=saved.right_index,
        stop_below=saved.stop_below,
    )
    if saved.right_index >= len(values):
        raise ValueError(f"{saved.source}: replay stopped before index {saved.right_index}")
    segment = values[saved.left_index : saved.right_index + 1]
    if segment[0] != saved.left_value or segment[-1] != saved.right_value:
        raise ValueError(f"{saved.source}: replay mismatch for seed {saved.seed}")
    return tuple(segment)


def actual_odd_reciprocal_sum(values: tuple[int, ...]) -> Fraction:
    """Return reciprocal sum over odd values before the endpoint."""
    return sum(
        (Fraction(1, value) for value in values[:-1] if value & 1),
        start=Fraction(0),
    )


def residual_for_window(window: RescoredWindow) -> int:
    """Return `rho - D*x` for the saved start and word."""
    affine = affine_for_parity_vector(window.word)
    denominator_gap = cycle_denominator(window.word)
    return affine.offset - denominator_gap * window.saved.left_value


def log2_fraction(value: Fraction) -> float:
    """Return approximate log2 for a positive fraction."""
    if value < 0:
        value = -value
    if value == 0:
        return float("-inf")
    return log2(value.numerator) - log2(value.denominator)


def profile_window(window: RescoredWindow) -> WindowHercherProfile:
    """Return Hercher-coordinate diagnostics for one rescored window."""
    values = replay_values(window)
    run_pairs = boundary_run_pairs(window.word)
    odd_reciprocal = actual_odd_reciprocal_sum(values)
    minimum = min(values[:-1])
    actual_load = minimum * odd_reciprocal / sum(window.word)
    affine = affine_for_parity_vector(window.word)
    residual = residual_for_window(window)
    residual_scale = Fraction(abs(residual), affine.denominator)
    return WindowHercherProfile(
        window=window,
        local_minima=len(run_pairs),
        max_one_run=max((one_run for one_run, _ in run_pairs), default=0),
        max_zero_run=max((zero_run for _, zero_run in run_pairs), default=0),
        actual_odd_reciprocal_sum=odd_reciprocal,
        actual_normalized_odd_load=actual_load,
        rational_normalized_odd_load=normalized_odd_reciprocal_load(window.word),
        residual=residual,
        residual_bits=abs(residual).bit_length(),
        residual_density_bits=log2_fraction(residual_scale),
        return_bits=-log2(window.relative_gap) if window.relative_gap else float("inf"),
    )


def discover_paths(paths: tuple[Path, ...]) -> tuple[Path, ...]:
    """Expand files and directories into markdown report paths."""
    discovered = []
    for path in paths:
        if path.is_dir():
            discovered.extend(sorted(path.glob("*.md")))
        elif path.exists():
            discovered.append(path)
    return tuple(discovered)


def profile_paths(paths: tuple[Path, ...]) -> tuple[HercherCohortSummary, ...]:
    """Return Hercher-coordinate summaries for saved reports."""
    summaries = []
    for path in paths:
        by_row: dict[tuple[int, int], list[WindowHercherProfile]] = {}
        for saved in parse_saved_records(path):
            window = rescore_record(saved)
            if window is None:
                continue
            by_row.setdefault(window.row, []).append(profile_window(window))
        for row, profiles in sorted(by_row.items()):
            summaries.append(
                HercherCohortSummary(
                    source=path,
                    row=row,
                    profiles=tuple(profiles),
                )
            )
    return tuple(summaries)


def range_summary(values: Iterable[float | int]) -> tuple[float, float, float]:
    """Return min/median/max."""
    ordered = sorted(float(value) for value in values)
    if not ordered:
        raise ValueError("cannot summarize empty values")
    return ordered[0], float(median(ordered)), ordered[-1]


def format_range(values: tuple[float, float, float], digits: int = 3) -> str:
    """Format min/median/max."""
    low, center, high = values
    return f"{low:.{digits}f}/{center:.{digits}f}/{high:.{digits}f}"


def source_text(path: Path) -> str:
    """Return compact source path."""
    return path.as_posix().removeprefix("tmp/integer_near_cycles/")


def print_summaries(summaries: tuple[HercherCohortSummary, ...]) -> None:
    """Print Hercher-coordinate profile table."""
    print("# Hercher-Coordinate Integer Window Profile")
    print()
    print(
        "| source | row | windows | Q bits | m | max k | max ell | "
        "actual load | rational load | residual bits | residual/2^n bits | "
        "floor | gcd bits |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        profiles = summary.profiles
        if not profiles:
            continue
        actual_load = range_summary(
            float(profile.actual_normalized_odd_load) for profile in profiles
        )
        rational_load = range_summary(
            float(profile.rational_normalized_odd_load) for profile in profiles
        )
        residual_density = range_summary(
            profile.residual_density_bits for profile in profiles
        )
        floor = range_summary(profile.window.floor_ratio for profile in profiles)
        absorbed = range_summary(profile.window.absorbed_bits for profile in profiles)
        print(
            f"| `{source_text(summary.source)}` | ({summary.row[0]},{summary.row[1]}) | "
            f"{len(profiles)} | "
            f"{format_range(range_summary(profile.return_bits for profile in profiles))} | "
            f"{format_range(range_summary(profile.local_minima for profile in profiles), 1)} | "
            f"{format_range(range_summary(profile.max_one_run for profile in profiles), 1)} | "
            f"{format_range(range_summary(profile.max_zero_run for profile in profiles), 1)} | "
            f"{format_range(actual_load)} | "
            f"{format_range(rational_load)} | "
            f"{format_range(range_summary(profile.residual_bits for profile in profiles), 1)} | "
            f"{format_range(residual_density)} | "
            f"{format_range(floor)} | "
            f"{format_range(absorbed, 2)} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="*", type=Path, default=[Path("tmp/integer_near_cycles")])
    args = parser.parse_args()
    print_summaries(profile_paths(discover_paths(tuple(args.paths))))


if __name__ == "__main__":
    main()
