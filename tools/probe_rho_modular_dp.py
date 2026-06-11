"""Exact modular DP for the fixed-row divisibility condition ``D | rho``.

For a near-critical row (n, u) with D = 2^n - 3^u > 0, enumerate all C(n,u)
words is expensive for large n but tracking rho mod D is cheap when D is small.

The DP state is (ones_seen m, rho_partial mod D), built right-to-left:
  - prepend 0 at position p: rho_partial unchanged, m unchanged
  - prepend 1 at position p (= n-1-j for step j):
        rho_partial += 3^m * 2^{n-1-j}  (mod D)

Running O(n * u * D) time and O(u * D) memory.  Practical for D <= 2M or so.

The output is an exact cycle-candidate count for the necessary congruence
condition, together with the density expected from a uniform residue heuristic.
It deliberately does not score symbolic candidate ``Xi/R``: that quantity is
identically 1 for positive-denominator formal cycle words and is therefore not
a useful discriminator.

PROGRESS {step}/{n} emitted as rows are processed.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from math import comb
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()


@dataclass(frozen=True)
class ModularDpResult:
    """Exact modular DP result for one (n, u) row."""

    n: int
    u: int
    d: int
    total_words: int
    candidate_count: int
    density: float
    expected_density: float
    expected_candidate_count: float
    density_ratio: float


def modular_dp(n: int, u: int) -> dict[tuple[int, int], int]:
    """Return count of words for each (m, rho_partial mod D).

    State: {(m, r): count} for ones_seen m and rho_partial r = rho mod D.
    Builds right-to-left over n bit positions.
    """
    d = 2**n - 3**u
    if d <= 0:
        raise ValueError(f"D = {d} <= 0")

    # Initial state: length-0 prefix, 0 ones, rho=0
    state: dict[tuple[int, int], int] = {(0, 0): 1}

    # Precompute 3^m mod D for m = 0..u and 2^p mod D for p = 0..n-1
    pow3 = [pow(3, m, d) for m in range(u + 1)]
    pow2 = [pow(2, p, d) for p in range(n)]

    for j in range(n):
        pos_from_left = n - 1 - j  # position of new bit (prepended from left)
        new_state: dict[tuple[int, int], int] = {}

        for (m, r), count in state.items():
            # Prepend 0: m unchanged, r unchanged
            key0 = (m, r)
            new_state[key0] = new_state.get(key0, 0) + count

            # Prepend 1 at pos_from_left: delta = 3^m * 2^pos_from_left mod D
            if m < u:
                delta = (pow3[m] * pow2[pos_from_left]) % d
                r1 = (r + delta) % d
                key1 = (m + 1, r1)
                new_state[key1] = new_state.get(key1, 0) + count

        state = new_state

    return state


def run_modular_dp(n: int, u: int, *, output: TextIO = sys.stdout) -> ModularDpResult:
    """Run the modular DP and return summary."""
    d = 2**n - 3**u
    total = comb(n, u)
    print(f"PROGRESS ({n},{u}) D={d:,} C={total:,} ...", file=output, flush=True)

    final = modular_dp(n, u)
    candidate_count = final.get((u, 0), 0)
    density = candidate_count / total
    expected_density = 1.0 / d
    expected_count = total / d

    return ModularDpResult(
        n=n,
        u=u,
        d=d,
        total_words=total,
        candidate_count=candidate_count,
        density=density,
        expected_density=expected_density,
        expected_candidate_count=expected_count,
        density_ratio=density / expected_density if expected_density > 0 else 0.0,
    )


def _default_rows(max_d: int = 2_000_000) -> list[tuple[int, int]]:
    candidates = [
        (6, 3),
        (8, 5),
        (11, 6),
        (13, 8),
        (16, 9),
        (16, 10),
        (19, 11),
        (21, 13),
        (24, 15),
        (27, 17),
    ]
    return [(n, u) for n, u in candidates if 0 < 2**n - 3**u <= max_d]


def _print_summary_header(output: TextIO) -> None:
    print(
        "| row | D | total | candidates | density | expected count | ratio |",
        file=output,
    )
    print("|---|---|---:|---:|---:|---:|---:|", file=output)


def _print_summary_row(res: ModularDpResult, output: TextIO) -> None:
    print(
        f"| ({res.n},{res.u}) | {res.d:,} | {res.total_words:,} "
        f"| {res.candidate_count:,} | {res.density:.4e} "
        f"| {res.expected_candidate_count:.4e} | {res.density_ratio:.4f} |",
        file=output,
        flush=True,
    )


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="N,U", default=None)
    parser.add_argument(
        "--max-d",
        type=int,
        default=2_000_000,
        help="Skip rows with D above this (modular DP becomes expensive).",
    )
    args = parser.parse_args(argv)

    from tools.survey_integer_near_cycles import parse_row

    rows = [parse_row(r) for r in args.rows] if args.rows else _default_rows(max_d=args.max_d)
    rows = [(n, u) for n, u in rows if 0 < 2**n - 3**u <= args.max_d]

    print(
        f"# Rho Modular DP  rows={len(rows)}  max_d={args.max_d:,}",
        flush=True,
    )
    _print_summary_header(sys.stdout)

    for n, u in rows:
        res = run_modular_dp(n, u, output=sys.stdout)
        _print_summary_row(res, sys.stdout)


if __name__ == "__main__":
    main()
