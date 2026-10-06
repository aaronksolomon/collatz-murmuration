"""Compute torus closure metrics for saved integer trajectory windows."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
from dataclasses import dataclass
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.tailored_trace_reverse_probe import read_forward_csv, trajectory_values_for_word


@dataclass(frozen=True)
class TorusClosureRecord:
    """Torus closure metrics for one saved candidate window."""

    row: tuple[int, int]
    start: int
    end: int
    floor_ratio: float
    return_bits: float
    xi: float
    target: float
    gap: float
    ratio: float
    odd_count: int
    top_contribution_share: float
    top5_contribution_share: float
    odd_min_bits: float
    odd_max_bits: float


def odd_step_values(values: tuple[int, ...], word: tuple[int, ...]) -> tuple[int, ...]:
    """Return trajectory values at odd steps."""
    return tuple(value for value, bit in zip(values[:-1], word, strict=True) if bit == 1)


def torus_target(row: tuple[int, int]) -> float:
    """Return R(n,u)=log2(2^n/3^u)=n-u log2(3)."""
    length, odd_steps = row
    return length - odd_steps * log2(3)


def xi_for_odd_values(values: tuple[int, ...]) -> tuple[float, tuple[float, ...]]:
    """Return Xi and individual odd-step correction terms."""
    contributions = tuple(log2(1.0 + 1.0 / (3 * value)) for value in values)
    return sum(contributions), contributions


def contribution_share(contributions: tuple[float, ...], top: int) -> float:
    """Return the share of total correction carried by the top terms."""
    total = sum(contributions)
    if total == 0:
        return 0.0
    return sum(sorted(contributions, reverse=True)[:top]) / total


def score_candidate(candidate) -> TorusClosureRecord:
    """Score one candidate read from a saved forward CSV."""
    values = trajectory_values_for_word(candidate.near_return.left_value, candidate.word)
    odds = odd_step_values(values, candidate.word)
    xi, contributions = xi_for_odd_values(odds)
    target = torus_target(candidate.row)
    gap = xi - target
    return TorusClosureRecord(
        row=candidate.row,
        start=values[0],
        end=values[-1],
        floor_ratio=candidate.ab_floor_ratio,
        return_bits=candidate.return_bits,
        xi=xi,
        target=target,
        gap=gap,
        ratio=xi / target if target else float("inf"),
        odd_count=len(odds),
        top_contribution_share=contribution_share(contributions, 1),
        top5_contribution_share=contribution_share(contributions, 5),
        odd_min_bits=log2(min(odds)) if odds else 0.0,
        odd_max_bits=log2(max(odds)) if odds else 0.0,
    )


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    ordered = sorted(values)
    return ordered[round(fraction * (len(ordered) - 1))]


def print_report(records: tuple[TorusClosureRecord, ...], *, top: int) -> None:
    """Print a markdown report."""
    print("# Torus Closure Metrics")
    print()
    if not records:
        print("No records.")
        return
    print("## Cohort")
    print()
    print(
        "| count | Xi/R q50/q90/top | gap q50/q90/top | "
        "top1 share q50/q90/top | top5 share q50/q90/top |"
    )
    print("|---:|---:|---:|---:|---:|")
    fields = {
        "ratio": tuple(record.ratio for record in records),
        "gap": tuple(record.gap for record in records),
        "top1": tuple(record.top_contribution_share for record in records),
        "top5": tuple(record.top5_contribution_share for record in records),
    }
    print(
        f"| {len(records)} | "
        f"{quantile(fields['ratio'], 0.5):.6g}/"
        f"{quantile(fields['ratio'], 0.9):.6g}/"
        f"{max(fields['ratio']):.6g} | "
        f"{quantile(fields['gap'], 0.5):.6g}/"
        f"{quantile(fields['gap'], 0.9):.6g}/"
        f"{max(fields['gap']):.6g} | "
        f"{quantile(fields['top1'], 0.5):.3f}/"
        f"{quantile(fields['top1'], 0.9):.3f}/"
        f"{max(fields['top1']):.3f} | "
        f"{quantile(fields['top5'], 0.5):.3f}/"
        f"{quantile(fields['top5'], 0.9):.3f}/"
        f"{max(fields['top5']):.3f} |"
    )
    print()
    print("## Top Floor Records")
    print()
    print(
        "| rank | row | floor | Q | Xi | R | Xi-R | Xi/R | top1 share | top5 share | "
        "odd min bits | odd max bits |"
    )
    print("|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for rank, record in enumerate(
        sorted(records, key=lambda item: item.floor_ratio, reverse=True)[:top],
        start=1,
    ):
        print(
            f"| {rank} | {record.row} | {record.floor_ratio:.4f} | "
            f"{record.return_bits:.3f} | {record.xi:.6g} | {record.target:.6g} | "
            f"{record.gap:.6g} | {record.ratio:.6g} | "
            f"{record.top_contribution_share:.3f} | {record.top5_contribution_share:.3f} | "
            f"{record.odd_min_bits:.2f} | {record.odd_max_bits:.2f} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--forward-csv", type=Path, required=True)
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.top <= 0:
        raise SystemExit("--top must be positive")

    records = tuple(score_candidate(candidate) for candidate in read_forward_csv(args.forward_csv))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(records, top=args.top)
        print(f"wrote report: {args.output}")
    else:
        print_report(records, top=args.top)


if __name__ == "__main__":
    main()
