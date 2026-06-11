"""Moment-based density approximation vs. exact for rho mod D.

Motivation: the cascade moment DP computes E[rho], Var[rho], skewness, and
kurtosis exactly.  For a Gaussian variable with the same mean and variance, the
characteristic function is

    mu_hat_gauss(xi) = exp(2*pi*i * xi * mu - 2*pi^2 * xi^2 * sigma^2)

and the density formula gives

    P_gauss(D | rho) = (1/D) * sum_{k=0}^{D-1}
                          exp(2*pi*i * k*mu/D - 2*pi^2 * k^2 * sigma^2 / D^2)

For rows with sigma_rho >> D (all tested near-critical rows), the Gaussian
decay factor exp(-2*pi^2 * k^2 * sigma^2/D^2) is astronomically small for
every k >= 1, so P_gauss -> 1/D regardless of mu.  This is the uniform
heuristic.

The exact density from the modular DP can be 0 for zero-candidate rows -- far
from 1/D.  This probe documents the gap: the Gaussian approximation is useless
for predicting the algebraic obstruction, even when sigma >> D.

Including skewness and kurtosis as an Edgeworth correction does not help for
these rows because the Gaussian envelope already kills the non-trivial k terms
before the cumulant corrections can matter.

Per-row output:
  - sigma_rho / D: the Gaussian regime indicator.  >> 1 means moments predict ~1/D.
  - gauss_density: the Gaussian CF approximation evaluated exactly (sum, not integral).
  - edgeworth_density: Gaussian + first cumulant corrections (skewness, kurtosis).
  - exact_density: from the modular DP.
  - equidist_ratio: exact_density * D  (1.0 = uniform heuristic, 0.0 = obstructed).

PROGRESS {step}/{n} emitted per row.
"""
# ruff: noqa: E402
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from math import comb, pi, sqrt
from typing import TextIO

import numpy as np

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_rho_modular_dp import modular_dp


@dataclass(frozen=True)
class MomentDensityResult:
    """Moment-based density approximation for one (n, u) row."""

    n: int
    u: int
    d: int
    total_words: int
    # Moments
    mean_rho: float
    sigma_rho: float
    skewness: float
    excess_kurtosis: float
    sigma_over_d: float     # sigma_rho / D; >> 1 => Gaussian decay kills non-trivial k
    # Approximations
    gauss_density: float    # Gaussian CF sum / D
    edgeworth_density: float  # + skewness and kurtosis corrections
    # Exact
    exact_density: float
    exact_count: int
    equidist_ratio: float   # exact_density * D  (uniform heuristic = 1.0)


def _moment_dp(n: int, u: int, max_r: int = 4) -> list[float]:
    """Right-to-left cascade moment DP; returns [mu_0, mu_1, ..., mu_{max_r}].

    mu_r = (1/C(n,u)) * sum_{b:|b|=u} rho(b)^r
    """
    from math import comb as _comb
    R = max_r
    binom = [[_comb(r, s) for s in range(R + 1)] for r in range(R + 1)]
    # State: M[m] = [mu_0, ..., mu_R] (unnormalized sums)
    M: dict[int, list[float]] = {0: [1.0] + [0.0] * R}

    pow3_int = [3**m for m in range(u + 1)]
    pow2_int = [1 << p for p in range(n)]

    for j in range(n):
        pos_from_left = n - 1 - j
        M_new: dict[int, list[float]] = {}
        for m, moments in M.items():
            # Append 0
            if m not in M_new:
                M_new[m] = [0.0] * (R + 1)
            for r in range(R + 1):
                M_new[m][r] += moments[r]
            # Append 1
            if m < u:
                delta = float(pow3_int[m] * pow2_int[pos_from_left])
                delta_pows = [delta**k for k in range(R + 1)]
                if m + 1 not in M_new:
                    M_new[m + 1] = [0.0] * (R + 1)
                for r in range(R + 1):
                    contrib = sum(
                        binom[r][s] * delta_pows[r - s] * moments[s]
                        for s in range(r + 1)
                    )
                    M_new[m + 1][r] += contrib
        M = M_new

    raw = M.get(u, [0.0] * (R + 1))
    total = _comb(n, u)
    return [x / total for x in raw]


def _cumulants_from_moments(moments: list[float]) -> list[float]:
    """Convert raw moments [mu_0..mu_4] to cumulants [kappa_1..kappa_4]."""
    mu1, mu2, mu3, mu4 = moments[1], moments[2], moments[3], moments[4]
    k1 = mu1
    k2 = mu2 - mu1**2
    k3 = mu3 - 3 * mu2 * mu1 + 2 * mu1**3
    k4 = mu4 - 4 * mu3 * mu1 - 3 * mu2**2 + 12 * mu2 * mu1**2 - 6 * mu1**4
    return [k1, k2, k3, k4]


def _gaussian_density_sum(d: int, mean: float, sigma: float) -> float:
    """Evaluate (1/D) * sum_{k=0}^{D-1} exp(2*pi*i*k*mu/D - 2*pi^2*k^2*sigma^2/D^2).

    Returns the real part (imaginary part cancels by symmetry).
    Uses numpy for the sum.
    """
    k = np.arange(d, dtype=np.float64)
    # Phase: exp(2*pi*i*k*mu/D) — real part is cos(2*pi*k*mu/D)
    phase = np.cos(2 * pi * k * mean / d)
    # Gaussian envelope: exp(-2*pi^2*k^2*sigma^2/D^2)
    envelope = np.exp(-2 * pi**2 * k**2 * sigma**2 / d**2)
    return float((envelope * phase).sum()) / d


def _edgeworth_density_sum(d: int, mean: float, sigma: float, k3: float, k4: float) -> float:
    """Edgeworth-corrected density: Gaussian * (1 + skew/6 * H3 + kurt/24 * H4 + ...).

    The correction enters via the characteristic function:
      mu_hat_ew(xi) = mu_hat_gauss(xi) * (1 + i^3*k3*(2*pi*xi)^3/6 + k4*(2*pi*xi)^4/24)

    After summing over k, the imaginary terms vanish (by symmetry) and we get
    a real correction to the Gaussian density.
    """
    k = np.arange(d, dtype=np.float64)
    xi = k / d  # xi_k = k/D
    # Gaussian base
    log_g = 2j * pi * k * mean / d - 2 * pi**2 * k**2 * sigma**2 / d**2
    g = np.exp(log_g)
    # Edgeworth correction factors (from CF Taylor expansion)
    xi2pi = 2 * pi * xi
    correction = 1.0 + (1j * xi2pi)**3 * k3 / 6.0 + (1j * xi2pi)**4 * k4 / 24.0
    return float((g * correction).real.sum()) / d


def run_moment_density(n: int, u: int, *, output: TextIO = sys.stdout) -> MomentDensityResult:
    """Compute moment-based density approximations and compare to exact."""
    d = 2**n - 3**u
    total = comb(n, u)
    print(f"PROGRESS ({n},{u}) D={d:,} ...", file=output, flush=True)

    moments = _moment_dp(n, u)
    kappas = _cumulants_from_moments(moments)
    mean = kappas[0]
    var = kappas[1]
    sigma = sqrt(max(var, 0.0))
    skew = kappas[2] / var**1.5 if var > 0 else 0.0
    exkurt = kappas[3] / var**2 if var > 0 else 0.0

    gauss = _gaussian_density_sum(d, mean, sigma)
    ew = _edgeworth_density_sum(d, mean, sigma, kappas[2], kappas[3])

    dp = modular_dp(n, u)
    exact_count = dp.get((u, 0), 0)
    exact_density = exact_count / total

    return MomentDensityResult(
        n=n,
        u=u,
        d=d,
        total_words=total,
        mean_rho=mean,
        sigma_rho=sigma,
        skewness=skew,
        excess_kurtosis=exkurt,
        sigma_over_d=sigma / d,
        gauss_density=gauss,
        edgeworth_density=ew,
        exact_density=exact_density,
        exact_count=exact_count,
        equidist_ratio=exact_density * d,
    )


def _default_rows() -> list[tuple[int, int]]:
    candidates = [
        (6, 3), (8, 5), (11, 6), (13, 8),
        (16, 9), (16, 10), (19, 11), (21, 13),
    ]
    return [(n, u) for n, u in candidates if 2**n - 3**u > 0]


def _print_header(output: TextIO) -> None:
    print(
        "| row | D | sigma/D | gauss_dens | ew_dens | exact_dens | equidist_ratio |",
        file=output,
    )
    print("|---|---:|---:|---:|---:|---:|---:|", file=output)


def _print_row(res: MomentDensityResult, output: TextIO) -> None:
    print(
        f"| ({res.n},{res.u}) | {res.d:,} | {res.sigma_over_d:.2e} "
        f"| {res.gauss_density:.4e} | {res.edgeworth_density:.4e} "
        f"| {res.exact_density:.4e} | {res.equidist_ratio:.4f} |",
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
    rows = [(n, u) for n, u in rows if 2**n - 3**u > 0]

    print(
        f"# Rho Moment Density Approximation  rows={len(rows)}",
        flush=True,
    )
    _print_header(sys.stdout)

    for n, u in rows:
        res = run_moment_density(n, u, output=sys.stdout)
        _print_row(res, sys.stdout)

    print(
        "\n## Interpretation\n"
        "sigma/D >> 1 for all rows => Gaussian predicts ~1/D (uniform heuristic).\n"
        "equidist_ratio = 0.0 for closed rows shows Gaussian approximation fails\n"
        "completely: the obstruction is algebraic, invisible to moments.",
        flush=True,
    )


if __name__ == "__main__":
    main()
