"""RMS CF magnitude scaling across the near-critical line.

For the full ensemble of C(n,u) words at row (n,u), the RMS of the non-trivial
CF magnitudes is:

    rms(n,u) = sqrt( (1/(D-1)) * Σ_{k=1}^{D-1} |μ̂(k/D)|^2 )

Parseval's identity gives:
    Σ_{k=0}^{D-1} |μ̂(k/D)|^2  =  D * E_{b,b'} [ 1_{ρ(b)≡ρ(b') mod D} ]

so rms^2 ≈ (D/(D-1)) * P(ρ≡ρ' mod D) - 1/(D-1).

Under uniform heuristic (ρ equidistributed mod D), rms² ≈ 1/(D-1), hence
rms ≈ 1/√(D-1) ≈ 1/√D.  The quantity rms × √D should then be ~1.

This probe tracks rms × √D across the near-critical line to test:
  (a) whether the scaling law rms ~ 1/√D holds,
  (b) whether zero-candidate rows (P(D|ρ)=0) show systematically different
      scaling from open rows,
  (c) how the scaling varies with D, n, u along the line 2^n ≈ 3^u.

PROGRESS {step}/{total} emitted per row.
"""
# ruff: noqa: E402
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from math import comb, sqrt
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
class CfScalingResult:
    """RMS CF scaling for one (n, u) row."""

    n: int
    u: int
    d: int
    total: int
    # CF statistics
    rms_nontrivial: float      # sqrt(mean |mu_hat(k/D)|^2 for k=1..D-1)
    max_nontrivial: float      # max |mu_hat(k/D)| for k=1..D-1
    rms_times_sqrtd: float     # rms * sqrt(D)  (should be ~1 under uniform heuristic)
    # Exact
    exact_count: int           # words with D | rho
    exact_density: float       # exact_count / C(n,u)
    is_zero_row: bool
    # Parseval check
    parseval_lhs: float        # (1/D) * sum |mu_hat|^2  (includes k=0)
    parseval_rhs: float        # exact collision prob P(rho ≡ rho' mod D)
    parseval_err: float        # |lhs - rhs|


def run_cf_scaling(n: int, u: int, *, output: TextIO = sys.stdout) -> CfScalingResult:
    d = 2**n - 3**u
    if d <= 0:
        raise ValueError(f"D = {d} <= 0 for ({n},{u})")

    total = comb(n, u)
    print(f"PROGRESS ({n},{u}) D={d} computing CF ...", file=output, flush=True)

    mu_hat = cf_dp(n, u)
    mags_sq = np.abs(mu_hat)**2

    # Non-trivial: k=1..D-1
    nontrivial_mags_sq = mags_sq[1:]
    rms = float(np.sqrt(nontrivial_mags_sq.mean()))
    max_nontrivial = float(np.sqrt(nontrivial_mags_sq.max()))

    # Exact count
    dp = modular_dp(n, u)
    exact_count = dp.get((u, 0), 0)
    exact_density = exact_count / total

    # Parseval: (1/D) * Σ |mu_hat(k/D)|^2 = E[1_{rho≡rho' mod D}]
    parseval_lhs = float(mags_sq.sum()) / d

    # RHS: Σ_{r=0}^{D-1} (count(r)/total)^2  where count(r) = #{b: rho≡r mod D}
    # From modular_dp, count(u, r) = dp.get((u,r),0)
    counts = np.array([dp.get((u, r), 0) for r in range(d)], dtype=np.float64)
    probs = counts / total
    parseval_rhs = float((probs**2).sum())

    return CfScalingResult(
        n=n,
        u=u,
        d=d,
        total=total,
        rms_nontrivial=rms,
        max_nontrivial=max_nontrivial,
        rms_times_sqrtd=rms * sqrt(d),
        exact_count=exact_count,
        exact_density=exact_density,
        is_zero_row=(exact_count == 0),
        parseval_lhs=parseval_lhs,
        parseval_rhs=parseval_rhs,
        parseval_err=abs(parseval_lhs - parseval_rhs),
    )


def _default_rows() -> list[tuple[int, int]]:
    candidates = [
        (6, 3), (8, 5), (10, 5), (11, 6), (12, 6), (13, 8),
        (16, 9), (16, 10), (19, 11), (21, 13),
    ]
    return [(n, u) for n, u in candidates if 0 < 2**n - 3**u]


def _print_header(output: TextIO) -> None:
    print(
        "| row | D | rms | rms×√D | max_mag | exact_dens | zero? | parseval_err |",
        file=output,
    )
    print("|---|---:|---:|---:|---:|---:|:---:|---:|", file=output)


def _print_row(res: CfScalingResult, output: TextIO) -> None:
    print(
        f"| ({res.n},{res.u}) | {res.d} | {res.rms_nontrivial:.4e} "
        f"| {res.rms_times_sqrtd:.4f} | {res.max_nontrivial:.4f} "
        f"| {res.exact_density:.4e} | {'Y' if res.is_zero_row else 'N'} "
        f"| {res.parseval_err:.2e} |",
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

    print(f"# Rho CF Scaling  rows={len(rows)}", flush=True)
    _print_header(sys.stdout)

    for step, (n, u) in enumerate(rows, 1):
        res = run_cf_scaling(n, u, output=sys.stdout)
        _print_row(res, sys.stdout)

    print(
        "\n## Interpretation\n"
        "rms×√D ≈ 1.0: consistent with uniform equidistribution of ρ mod D.\n"
        "rms×√D > 1.0: CF mass concentrated — ρ mod D is non-uniform.\n"
        "zero? = Y means exact density = 0 (algebraic obstruction).\n"
        "parseval_err < 1e-9: Parseval identity verified numerically.",
        flush=True,
    )


if __name__ == "__main__":
    main()
