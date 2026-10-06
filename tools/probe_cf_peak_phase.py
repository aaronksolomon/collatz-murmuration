"""Phase at the CF peak frequency across zero and open rows.

For each row (n, u) with D = 2^n - 3^u, the CF peak is the k* that maximizes
|μ̂(k*/D)|.  This probe records:

    peak_k:        argmax |μ̂(k/D)| for k=1..D-1
    peak_mag:      |μ̂(k*/D)|
    peak_phase/pi: arg(μ̂(k*/D)) / π  in (-1, 1]
    second_k, second_phase: runner-up frequency

Motivation: rms(n,u) doesn't separate zero from open rows.  Perhaps the CF
concentrates at a special phase (near 0, ±½, or ±1) for zero rows but not
open rows, which would be a signature of the algebraic obstruction.

If no pattern exists (random-looking phases for both classes), that confirms
the obstruction is entirely in the integer structure of the residues, not
captured by a simple phase alignment at the peak frequency.

PROGRESS {step}/{total} emitted per row.
"""
# ruff: noqa: E402
from __future__ import annotations

import argparse
import math
import sys
from dataclasses import dataclass
from math import pi
from typing import TextIO

import numpy as np

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_rho_cf_spectrum import cf_dp
from tools.probe_rho_modular_dp import modular_dp


@dataclass(frozen=True)
class PeakPhaseResult:
    n: int
    u: int
    d: int
    exact_count: int
    is_zero_row: bool
    peak_k: int
    peak_mag: float
    peak_phase_over_pi: float  # arg(mu_hat(peak_k/D)) / pi
    second_k: int
    second_mag: float
    second_phase_over_pi: float
    # conjugate: mu_hat(D-peak_k/D) = conj(mu_hat(peak_k/D)) for real rho
    # so phase at D-peak_k = -peak_phase. Confirm symmetry:
    conj_phase_over_pi: float   # phase at k=D-peak_k


def run_peak_phase(n: int, u: int, *, output: TextIO = sys.stdout) -> PeakPhaseResult:
    d = 2**n - 3**u
    if d <= 0:
        raise ValueError(f"D = {d} <= 0 for ({n},{u})")

    print(f"PROGRESS ({n},{u}) D={d} ...", file=output, flush=True)

    mu_hat = cf_dp(n, u)
    mags = np.abs(mu_hat[1:])   # k=1..D-1

    sorted_idx = np.argsort(mags)[::-1]
    peak_k = int(sorted_idx[0]) + 1    # +1 because we sliced from k=1
    second_k = int(sorted_idx[1]) + 1

    def _phase(k: int) -> float:
        v = complex(mu_hat[k])
        return math.atan2(v.imag, v.real) / pi

    # Exact count from modular DP
    dp = modular_dp(n, u)
    exact_count = dp.get((u, 0), 0)

    return PeakPhaseResult(
        n=n,
        u=u,
        d=d,
        exact_count=exact_count,
        is_zero_row=(exact_count == 0),
        peak_k=peak_k,
        peak_mag=float(mags[peak_k - 1]),
        peak_phase_over_pi=_phase(peak_k),
        second_k=second_k,
        second_mag=float(mags[second_k - 1]),
        second_phase_over_pi=_phase(second_k),
        conj_phase_over_pi=_phase(d - peak_k),
    )


def _default_rows() -> list[tuple[int, int]]:
    candidates = [
        (6, 3), (8, 5), (10, 5), (11, 6), (12, 6), (13, 8),
        (15, 9), (16, 9), (16, 10), (17, 10), (18, 11), (19, 11),
        (20, 12), (21, 13),
    ]
    return [(n, u) for n, u in candidates if 0 < 2**n - 3**u]


def _print_header(output: TextIO) -> None:
    print(
        "| row | D | zero? | peak_k | peak_mag | peak_phase/π | 2nd_k | 2nd_phase/π |",
        file=output,
    )
    print("|---|---:|:---:|---:|---:|---:|---:|---:|", file=output)


def _print_row(res: PeakPhaseResult, output: TextIO) -> None:
    print(
        f"| ({res.n},{res.u}) | {res.d} | {'Y' if res.is_zero_row else 'N'} "
        f"| {res.peak_k} | {res.peak_mag:.4f} | {res.peak_phase_over_pi:+.4f} "
        f"| {res.second_k} | {res.second_phase_over_pi:+.4f} |",
        file=output,
        flush=True,
    )


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="n/u", default=None)
    args = parser.parse_args(argv)

    from tools.survey_integer_near_cycles import parse_row

    rows = (
        [parse_row(r) for r in args.rows]
        if args.rows
        else _default_rows()
    )
    rows = [(n, u) for n, u in rows if 0 < 2**n - 3**u]

    print(f"# CF Peak Phase  rows={len(rows)}", flush=True)
    _print_header(sys.stdout)

    for n, u in rows:
        res = run_peak_phase(n, u, output=sys.stdout)
        _print_row(res, sys.stdout)

    print(
        "\n## Notes\n"
        "peak_phase/π: if phases cluster near 0/±1 for zero rows vs random for open,\n"
        "  that would be a phase-based signature of the obstruction.\n"
        "conj check: phase at D-peak_k should equal -peak_phase (conjugate symmetry).",
        flush=True,
    )


if __name__ == "__main__":
    main()
