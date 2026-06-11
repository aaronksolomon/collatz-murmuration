"""Residue distribution of rho mod D across zero and open rows.

For zero rows P(D|rho)=0 exactly.  This probe asks the narrower question:
is rho mod D approximately uniform on {1,...,D-1} for zero rows?

Under the uniform-on-nonzero hypothesis:
    count(r) ≈ C(n,u) / (D-1)  for each r in {1,...,D-1}

This is measured via:
  - chi2_nonzero: chi-squared statistic vs uniform on {1,...,D-1}
  - max_dev_frac:  max_r |count(r) - C(n,u)/(D-1)| / (C(n,u)/(D-1))
  - occupied_frac: fraction of non-zero residues with count > 0

For open rows the same statistics are reported over {1,...,D-1} (excluding
the elevated r=0 class), to compare non-zero-residue uniformity.

PROGRESS {step}/{total} per row.
"""
# ruff: noqa: E402
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from math import comb
from typing import TextIO

import numpy as np

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_rho_modular_dp import modular_dp


@dataclass(frozen=True)
class ResidueHistogramResult:
    n: int
    u: int
    d: int
    total: int
    exact_count: int        # words with rho ≡ 0 mod D
    is_zero_row: bool
    # Non-zero residue statistics
    nonzero_words: int      # total - exact_count
    expected_per_nonzero: float   # nonzero_words / (D-1)
    max_count: int          # max count(r) for r in {1,...,D-1}
    min_count: int          # min count(r) for r in {1,...,D-1}
    max_dev_frac: float     # max |count(r) - expected| / expected
    chi2_nonzero: float     # chi-squared vs uniform on {1,...,D-1}
    occupied_frac: float    # fraction of r in {1,...,D-1} with count(r) > 0
    counts: tuple[int, ...]  # counts[r] for r=0..D-1 (full histogram)


def run_residue_histogram(
    n: int, u: int, *, output: TextIO = sys.stdout
) -> ResidueHistogramResult:
    d = 2**n - 3**u
    if d <= 0:
        raise ValueError(f"D = {d} <= 0 for ({n},{u})")

    total = comb(n, u)
    print(f"PROGRESS ({n},{u}) D={d} ...", file=output, flush=True)

    dp = modular_dp(n, u)
    counts = np.array([dp.get((u, r), 0) for r in range(d)], dtype=np.int64)

    exact_count = int(counts[0])
    nonzero_words = total - exact_count
    nonzero_counts = counts[1:]  # r = 1..D-1

    expected = nonzero_words / (d - 1) if d > 1 else 0.0
    max_dev_frac = (
        float(np.max(np.abs(nonzero_counts - expected))) / expected
        if expected > 0
        else 0.0
    )
    chi2 = float(np.sum((nonzero_counts - expected) ** 2 / expected)) if expected > 0 else 0.0
    occupied = int(np.sum(nonzero_counts > 0))

    return ResidueHistogramResult(
        n=n,
        u=u,
        d=d,
        total=total,
        exact_count=exact_count,
        is_zero_row=(exact_count == 0),
        nonzero_words=nonzero_words,
        expected_per_nonzero=expected,
        max_count=int(nonzero_counts.max()),
        min_count=int(nonzero_counts.min()),
        max_dev_frac=max_dev_frac,
        chi2_nonzero=chi2,
        occupied_frac=occupied / (d - 1),
        counts=tuple(int(c) for c in counts),
    )


def _print_histogram(res: ResidueHistogramResult, output: TextIO) -> None:
    """Print full count(r) table for small D."""
    print(f"\n  Residue histogram for ({res.n},{res.u}) D={res.d}:", file=output)
    for r, c in enumerate(res.counts):
        marker = " <-- r=0" if r == 0 else ""
        print(f"    r={r:4d}  count={c:5d}{marker}", file=output)
    output.flush()


def _default_rows() -> list[tuple[int, int]]:
    candidates = [
        (6, 3), (8, 5), (10, 5), (11, 6), (12, 6), (13, 8),
        (15, 9), (16, 9), (16, 10), (17, 10), (18, 11), (19, 11),
        (20, 12), (21, 13),
    ]
    return [(n, u) for n, u in candidates if 0 < 2**n - 3**u]


def _print_header(output: TextIO) -> None:
    print(
        "| row | D | zero? | nonzero_words | expected/r | max_dev% | chi2 | occupied% |",
        file=output,
    )
    print("|---|---:|:---:|---:|---:|---:|---:|---:|", file=output)


def _print_row(res: ResidueHistogramResult, output: TextIO) -> None:
    print(
        f"| ({res.n},{res.u}) | {res.d} | {'Y' if res.is_zero_row else 'N'} "
        f"| {res.nonzero_words} | {res.expected_per_nonzero:.2f} "
        f"| {res.max_dev_frac * 100:.1f}% | {res.chi2_nonzero:.1f} "
        f"| {res.occupied_frac * 100:.1f}% |",
        file=output,
        flush=True,
    )


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="n,u", default=None)
    parser.add_argument(
        "--histogram", action="store_true",
        help="Print full count(r) table for small D rows.",
    )
    parser.add_argument("--max-d-histogram", type=int, default=100,
                        help="Only print histogram for D <= this (default 100).")
    args = parser.parse_args(argv)

    from tools.survey_integer_near_cycles import parse_row

    rows = (
        [parse_row(r) for r in args.rows]
        if args.rows
        else _default_rows()
    )
    rows = [(n, u) for n, u in rows if 0 < 2**n - 3**u]

    print(f"# Residue Histogram  rows={len(rows)}", flush=True)
    _print_header(sys.stdout)

    for n, u in rows:
        res = run_residue_histogram(n, u, output=sys.stdout)
        _print_row(res, sys.stdout)
        if args.histogram and res.d <= args.max_d_histogram:
            _print_histogram(res, sys.stdout)

    print(
        "\n## Notes\n"
        "max_dev%: max |count(r) - expected| / expected over r in {1,...,D-1}.\n"
        "chi2: chi-squared vs uniform on {1,...,D-1}; D-2 degrees of freedom.\n"
        "occupied%: fraction of non-zero residues with at least one word.\n"
        "Uniform hypothesis: max_dev% small, chi2 ≈ D-2, occupied% ≈ 100%.",
        flush=True,
    )


if __name__ == "__main__":
    main()
