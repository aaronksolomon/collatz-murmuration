"""Summarize pure relative return quality from saved integer near-return reports."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.rescore_integer_near_cycle_frontiers import (
    RescoredWindow,
    parse_saved_records,
    rescore_record,
)


@dataclass(frozen=True)
class ReturnQualityRecord:
    """One saved integer near-return window scored by pure relative quality."""

    source: Path
    window: RescoredWindow

    @property
    def return_bits(self) -> float:
        """Return ``-log2(relative gap)``."""
        if self.window.relative_gap == 0:
            return float("inf")
        return -log2(self.window.relative_gap)


def discover_paths(paths: tuple[Path, ...]) -> tuple[Path, ...]:
    """Expand files and directories into markdown report paths."""
    discovered = []
    for path in paths:
        if path.is_dir():
            discovered.extend(sorted(path.glob("*.md")))
        elif path.exists():
            discovered.append(path)
    return tuple(discovered)


def quality_records(paths: tuple[Path, ...]) -> tuple[ReturnQualityRecord, ...]:
    """Return rescored quality records from saved reports."""
    records = []
    for path in paths:
        for saved in parse_saved_records(path):
            window = rescore_record(saved)
            if window is not None:
                records.append(ReturnQualityRecord(source=path, window=window))
    return tuple(records)


def source_text(path: Path) -> str:
    """Return compact path text for reports under ``tmp/integer_near_cycles``."""
    text = path.as_posix()
    return text.removeprefix("tmp/integer_near_cycles/")


def print_quality_table(
    records: tuple[ReturnQualityRecord, ...],
    *,
    top: int,
    target_bits: float,
) -> None:
    """Print top records by pure relative return quality."""
    ranked = sorted(records, key=lambda record: record.return_bits, reverse=True)
    hits = tuple(record for record in ranked if record.return_bits >= target_bits)

    print("# Integer Return-Quality Summary")
    print()
    print(f"target bits: {target_bits:g}")
    print(f"records: {len(records)}")
    print(f"hits: {len(hits)}")
    if ranked:
        print(f"best bits: {ranked[0].return_bits:.3f}")
    print()
    print(
        "| source | seed | pair | row | rel gap | return bits | floor | "
        "absorbed bits | gcd |"
    )
    print("|---|---:|---|---:|---:|---:|---:|---:|---:|")
    for record in ranked[:top]:
        window = record.window
        saved = window.saved
        print(
            f"| `{source_text(record.source)}` | {saved.seed} | "
            f"{saved.left_value}:{saved.right_value} | "
            f"({window.row[0]},{window.row[1]}) | {window.relative_gap:.6g} | "
            f"{record.return_bits:.3f} | {window.floor_ratio:.3f} | "
            f"{window.absorbed_bits:.2f} | {window.absorbed_gcd} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="*", type=Path, default=[Path("tmp/integer_near_cycles")])
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--target-bits", type=float, default=16.0)
    args = parser.parse_args()

    if args.top <= 0:
        raise SystemExit("--top must be positive")

    paths = discover_paths(tuple(args.paths))
    print_quality_table(quality_records(paths), top=args.top, target_bits=args.target_bits)


if __name__ == "__main__":
    main()
