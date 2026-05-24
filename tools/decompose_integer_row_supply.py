"""Decompose saved integer near-return windows by row supply and word quality."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import re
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

from collatz.cycles import affine_for_parity_vector
from tools.rescore_integer_near_cycle_frontiers import (
    RescoredWindow,
    parse_saved_records,
    rescore_record,
)

SEEDS_RE = re.compile(r"\bseeds (?P<seeds>\d+)\b")
MATCHED_RE = re.compile(r"\bmatched seed excursions (?P<matched>\d+)\b")


@dataclass(frozen=True)
class ReportSupply:
    """Parsed report-level row-supply counts."""

    source: Path
    seeds: int | None
    matched: int | None

    @property
    def supply_rate(self) -> float | None:
        """Return matched / seeds when both counts are available."""
        if self.seeds in {None, 0} or self.matched is None:
            return None
        return self.matched / self.seeds


@dataclass(frozen=True)
class WindowSupplyMetric:
    """One integer window decomposed by cylinder and word-quality axes."""

    window: RescoredWindow
    start_bits: int
    fixed_point_bits: float
    cylinder_gap_bits: float


@dataclass(frozen=True)
class RowSupplySummary:
    """Aggregate supply decomposition for one report-row group."""

    source: Path
    row: tuple[int, int]
    report_supply: ReportSupply
    windows: tuple[WindowSupplyMetric, ...]


def parse_report_supply(path: Path) -> ReportSupply:
    """Parse seed and matched-excursion counts from one report."""
    text = path.read_text()
    seeds_match = SEEDS_RE.search(text)
    matched_match = MATCHED_RE.search(text)
    return ReportSupply(
        source=path,
        seeds=int(seeds_match.group("seeds")) if seeds_match else None,
        matched=int(matched_match.group("matched")) if matched_match else None,
    )


def log2_fraction(value: Fraction) -> float:
    """Return an efficient approximate log2 for a positive fraction."""
    if value < 0:
        value = -value
    if value == 0:
        return float("-inf")
    return log2(value.numerator) - log2(value.denominator)


def window_metric(window: RescoredWindow) -> WindowSupplyMetric:
    """Return cylinder-location metrics for one rescored integer window."""
    affine = affine_for_parity_vector(window.word)
    fixed_point = affine.fixed_point()
    start = window.saved.left_value
    return WindowSupplyMetric(
        window=window,
        start_bits=start.bit_length(),
        fixed_point_bits=log2_fraction(fixed_point),
        cylinder_gap_bits=log2_fraction(Fraction(start) - fixed_point),
    )


def range_summary(values: Iterable[float | int]) -> tuple[float, float, float]:
    """Return min/median/max range."""
    ordered = sorted(float(value) for value in values)
    if not ordered:
        raise ValueError("cannot summarize empty values")
    return ordered[0], float(median(ordered)), ordered[-1]


def format_range(values: tuple[float, float, float] | None, digits: int = 3) -> str:
    """Format min/median/max range."""
    if values is None:
        return "-"
    low, center, high = values
    return f"{low:.{digits}f}/{center:.{digits}f}/{high:.{digits}f}"


def format_optional(value: float | None, digits: int = 6) -> str:
    """Format optional float."""
    return "-" if value is None else f"{value:.{digits}g}"


def summarize_paths(paths: tuple[Path, ...]) -> tuple[RowSupplySummary, ...]:
    """Parse reports and return row-supply summaries."""
    summaries = []
    for path in paths:
        report = parse_report_supply(path)
        by_row: dict[tuple[int, int], list[WindowSupplyMetric]] = {}
        for saved in parse_saved_records(path):
            window = rescore_record(saved)
            if window is None:
                continue
            by_row.setdefault(window.row, []).append(window_metric(window))
        for row, windows in sorted(by_row.items()):
            summaries.append(
                RowSupplySummary(
                    source=path,
                    row=row,
                    report_supply=report,
                    windows=tuple(windows),
                )
            )
    return tuple(summaries)


def print_summaries(summaries: tuple[RowSupplySummary, ...]) -> None:
    """Print row-supply decomposition table."""
    print("# Integer Row-Supply Decomposition")
    print()
    print(
        "| source | row | seeds | matched | supply rate | usable windows | "
        "rel gap min/med/max | floor min/med/max | absorbed bits min/med/max | "
        "max gcd | start bits min/med/max | fixed bits min/med/max | "
        "cylinder gap bits min/med/max |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        windows = summary.windows
        supply = summary.report_supply
        source = summary.source.as_posix()
        if source.startswith("tmp/integer_near_cycles/"):
            source = source.removeprefix("tmp/integer_near_cycles/")
        rel_gap = (
            range_summary(metric.window.relative_gap for metric in windows) if windows else None
        )
        floor = range_summary(metric.window.floor_ratio for metric in windows) if windows else None
        absorbed = (
            range_summary(metric.window.absorbed_bits for metric in windows) if windows else None
        )
        start_bits = range_summary(metric.start_bits for metric in windows) if windows else None
        fixed_bits = (
            range_summary(metric.fixed_point_bits for metric in windows) if windows else None
        )
        gap_bits = (
            range_summary(metric.cylinder_gap_bits for metric in windows) if windows else None
        )
        max_gcd = max((metric.window.absorbed_gcd for metric in windows), default=0)
        print(
            f"| `{source}` | ({summary.row[0]},{summary.row[1]}) | "
            f"{supply.seeds if supply.seeds is not None else '-'} | "
            f"{supply.matched if supply.matched is not None else '-'} | "
            f"{format_optional(supply.supply_rate)} | {len(windows)} | "
            f"{format_range(rel_gap, 4)} | {format_range(floor)} | "
            f"{format_range(absorbed, 2)} | {max_gcd} | "
            f"{format_range(start_bits, 1)} | {format_range(fixed_bits, 1)} | "
            f"{format_range(gap_bits, 1)} |"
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


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="*", type=Path, default=[Path("tmp/integer_near_cycles")])
    args = parser.parse_args()
    print_summaries(summarize_paths(discover_paths(tuple(args.paths))))


if __name__ == "__main__":
    main()
