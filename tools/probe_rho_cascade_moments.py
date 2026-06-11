"""Exact moment DP for the rho cascade on fixed (n, u) Collatz rows.

For a parity word b of length n with u ones, define:

    rho(b) = sum_{k=0}^{u-1}  3^{u-1-k} * 2^{pos_k}

where pos_0 < pos_1 < ... < pos_{u-1} are the positions of the ones.

The moment DP builds right-to-left.  Building a right-prefix of length j with
m ones in state M[j][m] = (mu_0, mu_1, ..., mu_R) where

    mu_r = sum_{right-prefixes of length j with m ones} rho_partial^r

Transition on appending a 1 at position (n-1-j) from the left:
  contribution delta = 3^m * 2^{n-1-j}  (m = ones already in the prefix)
  mu_r_new += sum_s C(r,s) * delta^{r-s} * mu_s_old   (binomial expansion)

Transition on appending a 0: mu_r_new += mu_r_old (rho unchanged).

After n steps with m=u ones, M[n][u] gives exact moments of rho over all
C(n,u) words in the row.

Derived statistics emitted per row:
  - E[rho], Var[rho], skewness, excess kurtosis
  - E[F], Var[F] where F = (2^{n+3} - rho) / 3^u
  - E[G], Var[G] where G = F / (4/3)^n  (the martingale normalisation)
  - The zero-rho scale G_0 = 2^{n+3} / (3^u * (4/3)^n), reported only as a
    reference scale, not as a row-conditioned theoretical mean
  - Chebyshev-scale dispersion around E[G]

Rows are configurable; default targets near-critical rows up to n=28.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from math import comb, sqrt
from typing import Sequence, TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.survey_integer_near_cycles import parse_row

_MAX_MOMENT = 4  # compute up to 4th raw moment


@dataclass(frozen=True)
class MomentResult:
    """Exact raw and central moments for one (n, u) row."""

    n: int
    u: int
    d: int
    count: int
    raw_moments: tuple[int, ...]
    mean_rho: float
    var_rho: float
    skewness: float
    excess_kurtosis: float
    mean_f: float
    var_f: float
    mean_g: float
    var_g: float
    zero_rho_mean_g: float


def _moment_dp(n: int, u: int, max_r: int = _MAX_MOMENT) -> list[int]:
    """Return raw moments (mu_0, mu_1, ..., mu_R) of rho over all C(n,u) words.

    Uses the right-to-left cascade.  State M[j][m] is a list of (max_r+1) integers.
    We only store two layers at a time to save memory.
    """
    R = max_r

    # M[m] = list of R+1 moments for right-prefixes of current length with m ones
    # initialise: length 0, m=0, rho_partial=0 => mu_0=1, rest=0
    M: dict[int, list[int]] = {0: [1] + [0] * R}

    # Precompute binomial coefficients
    binom = [[comb(r, s) for s in range(R + 1)] for r in range(R + 1)]

    for j in range(n):
        # position from left = n-1-j (rightmost first)
        pos_from_left = n - 1 - j
        M_new: dict[int, list[int]] = {}

        for m, moments in M.items():
            # Append 0: rho unchanged, m unchanged
            if m not in M_new:
                M_new[m] = [0] * (R + 1)
            for r in range(R + 1):
                M_new[m][r] += moments[r]

            # Append 1 at position pos_from_left: delta = 3^m * 2^pos_from_left
            if m < u:
                delta = 3**m * (1 << pos_from_left)
                m1 = m + 1
                if m1 not in M_new:
                    M_new[m1] = [0] * (R + 1)
                # (rho + delta)^r = sum_s C(r,s) delta^{r-s} rho^s
                # accumulate into M_new[m1][r]
                delta_powers = [delta**k for k in range(R + 1)]
                for r in range(R + 1):
                    contrib = sum(
                        binom[r][s] * delta_powers[r - s] * moments[s] for s in range(r + 1)
                    )
                    M_new[m1][r] += contrib

        M = M_new

    return M.get(u, [0] * (R + 1))


def _central_moments(raw: Sequence[int]) -> tuple[float, float, float, float]:
    """Return mean, variance, skewness, excess_kurtosis from raw moments."""
    count = raw[0]
    if count == 0:
        return 0.0, 0.0, 0.0, 0.0
    mean = raw[1] / count
    mu2 = raw[2] / count - mean**2
    var = max(0.0, mu2)
    if len(raw) < 3 or var == 0.0:
        return mean, var, 0.0, 0.0
    mu3 = raw[3] / count - 3 * mean * mu2 - mean**3
    if len(raw) < 4:
        return mean, var, mu3 / var**1.5 if var > 0 else 0.0, 0.0
    mu4 = raw[4] / count - 4 * mean * mu3 - 6 * mean**2 * mu2 - mean**4
    skew = mu3 / var**1.5 if var > 0 else 0.0
    kurt = (mu4 / var**2 - 3) if var > 0 else 0.0
    return mean, var, skew, kurt


def probe_row_moments(n: int, u: int) -> MomentResult:
    """Compute exact moments of rho for all C(n,u) words."""
    d = 2**n - 3**u
    raw = _moment_dp(n, u)
    count = int(round(raw[0]))
    mean_r, var_r, skew, kurt = _central_moments(raw)

    # F = (2^{n+3} - rho) / 3^u  = A - B*rho  where A=2^{n+3}/3^u, B=1/3^u
    three_u = float(3**u)
    A = (1 << (n + 3)) / three_u
    B = 1.0 / three_u
    mean_f = A - B * mean_r
    var_f = (B**2) * var_r

    # G = F / (4/3)^n
    four_thirds_n = (4.0 / 3.0) ** n
    mean_g = mean_f / four_thirds_n
    var_g = var_f / (four_thirds_n**2)

    # This is a reference scale only.  The row-conditioned mean is mean_g above.
    zero_rho_mean_g = A / four_thirds_n

    return MomentResult(
        n=n,
        u=u,
        d=d,
        count=count,
        raw_moments=tuple(raw),
        mean_rho=mean_r,
        var_rho=var_r,
        skewness=skew,
        excess_kurtosis=kurt,
        mean_f=mean_f,
        var_f=var_f,
        mean_g=mean_g,
        var_g=var_g,
        zero_rho_mean_g=zero_rho_mean_g,
    )


def _default_rows() -> list[tuple[int, int]]:
    """Near-critical rows for the standard Collatz map, n<=28."""
    candidates = [
        (6, 3),
        (8, 5),
        (11, 6),
        (13, 8),
        (16, 9),
        (16, 10),
        (19, 11),
        (21, 13),
        (24, 14),
        (24, 15),
        (27, 16),
        (27, 17),
        (28, 17),
    ]
    return [(n, u) for n, u in candidates if 2**n - 3**u > 0]


def _print_header(output: TextIO) -> None:
    cols = "| row | D | count | E[rho] | SD[rho] | skew | kurt | E[F] | SD[F] | E[G] | SD[G] |"
    print(cols, file=output)
    print("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|", file=output)


def _print_result(res: MomentResult, output: TextIO) -> None:
    sd_r = sqrt(res.var_rho) if res.var_rho > 0 else 0.0
    sd_f = sqrt(res.var_f) if res.var_f > 0 else 0.0
    sd_g = sqrt(res.var_g) if res.var_g > 0 else 0.0
    print(
        f"| ({res.n},{res.u}) | {res.d:,} | {res.count:,} "
        f"| {res.mean_rho:.3e} | {sd_r:.3e} "
        f"| {res.skewness:.3f} | {res.excess_kurtosis:.3f} "
        f"| {res.mean_f:.4f} | {sd_f:.4f} "
        f"| {res.mean_g:.4f} | {sd_g:.4f} |",
        file=output,
        flush=True,
    )


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rows",
        nargs="+",
        metavar="N,U",
        default=None,
        help="Rows to probe as N,U pairs (e.g. 28,17 16,10).  Default: near-critical set.",
    )
    args = parser.parse_args(argv)

    if args.rows:
        rows = [parse_row(r) for r in args.rows]
        for n, u in rows:
            if 2**n - 3**u <= 0:
                print(f"Row ({n},{u}) has D<=0, skipping.", file=sys.stderr)
        rows = [(n, u) for n, u in rows if 2**n - 3**u > 0]
    else:
        rows = _default_rows()

    print(f"# Rho Cascade Moment DP  rows={len(rows)}", flush=True)
    _print_header(sys.stdout)

    all_results: list[MomentResult] = []
    for n, u in rows:
        print(f"PROGRESS computing ({n},{u}) ...", flush=True)
        res = probe_row_moments(n, u)
        _print_result(res, sys.stdout)
        all_results.append(res)

    print("\n## Scale check  E[G] vs zero-rho reference", flush=True)
    print("| row | E[G] | G_0 if rho=0 | ratio |", flush=True)
    print("|---|---:|---:|---:|", flush=True)
    for res in all_results:
        ratio = res.mean_g / res.zero_rho_mean_g if res.zero_rho_mean_g else float("nan")
        print(
            f"| ({res.n},{res.u}) | {res.mean_g:.6f} | {res.zero_rho_mean_g:.6f} | {ratio:.6f} |",
            flush=True,
        )

    print("\n## Large-deviation rate estimate", flush=True)
    print("| row | E[G] | SD[G] | CV[G] | P(G > 2*E[G]) upper |", flush=True)
    print("|---|---:|---:|---:|---:|", flush=True)
    for res in all_results:
        if res.var_g <= 0 or res.mean_g <= 0:
            continue
        sd_g = sqrt(res.var_g)
        cv = sd_g / res.mean_g
        # Chebyshev bound: P(G > 2*E[G]) = P(G - E[G] > E[G]) <= Var/(E[G])^2
        cheby = res.var_g / (res.mean_g**2)
        print(
            f"| ({res.n},{res.u}) | {res.mean_g:.4f} | {sd_g:.4f} | {cv:.4f} | {cheby:.4f} |",
            flush=True,
        )


if __name__ == "__main__":
    main()
