"""Characteristic function spectrum of rho over parity words.

For a row (n, u) with D = 2^n - 3^u > 0, the cycle-candidate density satisfies
the exact identity

    P(D | rho) = (1/D) * sum_{k=0}^{D-1}  mu_hat(k/D)

where the characteristic function is

    mu_hat(xi) = E[ exp(2*pi*i * xi * rho(b)) ]
               = (1/C(n,u)) * sum_{b: |b|=u}  exp(2*pi*i * xi * rho(b)).

This probe computes mu_hat(k/D) for all k = 0, ..., D-1 via the same
right-to-left cascade DP as probe_rho_modular_dp, but with complex weights
instead of integer counts.

The density recovered from the CF sum is verified against the exact modular DP
count.

Key diagnostics per row:
  - max_nontrivial_mag: max |mu_hat(k/D)| for k > 0.
      Near 0 => rho is nearly equidistributed mod D (Gaussian regime).
      Near 1 => strong modular concentration; algebraic structure present.
  - equidist_gap: rms of |mu_hat(k/D)| over k > 0.
      Exactly 0 <=> rho is perfectly uniform mod D.
  - cf_density: (1/D) * Re(sum_k mu_hat(k/D)).  Must match modular DP.
  - For zero-candidate rows: sum_{k>0} mu_hat(k/D) = -1 exactly; the probe
    reports how that -1 is distributed across the non-trivial k.

Memory: O(u * D) complex128 values.  Default --max-d 600000 keeps peak
usage below ~150 MB for typical near-critical rows.

PROGRESS {step}/{n} emitted as bit positions are processed.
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
class CfSpectrumResult:
    """CF spectrum summary for one (n, u) row."""

    n: int
    u: int
    d: int
    total_words: int
    # Density recovered from CF vs. exact modular DP
    cf_density: float          # (1/D)*Re(sum mu_hat); should equal modular density
    cf_density_imag: float     # imaginary part; should be ~0
    modular_dp_count: int
    modular_dp_density: float
    density_match_err: float   # |cf_density - modular_dp_density|
    # Spectrum shape
    max_nontrivial_mag: float  # max |mu_hat(k/D)| for k > 0
    mean_nontrivial_mag: float
    rms_nontrivial_mag: float  # = equidistribution gap
    # For zero-candidate rows: sum_{k>0} mu_hat should be -1
    nontrivial_sum_real: float
    nontrivial_sum_imag: float
    # Full magnitude profile (length D)
    magnitudes: tuple[float, ...]


def cf_dp(n: int, u: int) -> np.ndarray:
    """Compute mu_hat(k/D) for k = 0..D-1 via the cascade CF DP.

    Returns ndarray of shape (D,) with complex128 values, normalized
    so that mu_hat(0) = 1.0 exactly and P(D|rho) = Re(mean(result)).
    """
    d = 2**n - 3**u
    if d <= 0:
        raise ValueError(f"D = {d} <= 0 for ({n},{u})")

    # base_phases[r] = exp(2*pi*i*r/D)  for r = 0..D-1
    k_arr = np.arange(d, dtype=np.int64)
    base_phases = np.exp(2j * pi * k_arr / d)

    # State: state[m] = ndarray of shape (D,)
    #   state[m][k] = (unnormalized) sum over right-prefixes of length j
    #                 with m ones of  exp(2*pi*i * k * rho_partial / D)
    state: dict[int, np.ndarray] = {0: np.ones(d, dtype=np.complex128)}

    pow3 = [pow(3, m, d) for m in range(u + 1)]
    pow2 = [pow(2, p, d) for p in range(n)]

    for j in range(n):
        pos_from_left = n - 1 - j
        new_state: dict[int, np.ndarray] = {}

        for m, cf_vec in state.items():
            # Append 0: m and rho unchanged
            if m not in new_state:
                new_state[m] = np.zeros(d, dtype=np.complex128)
            new_state[m] += cf_vec

            # Append 1 at pos_from_left: rho gains delta = 3^m * 2^pos mod D
            if m < u:
                delta = (pow3[m] * pow2[pos_from_left]) % d
                if m + 1 not in new_state:
                    new_state[m + 1] = np.zeros(d, dtype=np.complex128)
                # Multiply each k component by exp(2*pi*i * k * delta / D)
                # = base_phases[(k * delta) % D]
                phase_vec = base_phases[(k_arr * delta) % d]
                new_state[m + 1] += cf_vec * phase_vec

        state = new_state

    raw = state.get(u)
    if raw is None:
        return np.zeros(d, dtype=np.complex128)
    # Normalize to get mu_hat: divide by C(n,u)
    return raw / comb(n, u)


def run_cf_spectrum(n: int, u: int, *, output: TextIO = sys.stdout) -> CfSpectrumResult:
    """Compute and summarize the CF spectrum for row (n, u)."""
    d = 2**n - 3**u
    total = comb(n, u)
    print(f"PROGRESS ({n},{u}) D={d:,} computing CF DP ...", file=output, flush=True)

    mu_hat = cf_dp(n, u)

    # Density from CF sum
    cf_sum = mu_hat.sum()
    cf_density = float(cf_sum.real) / d
    cf_density_imag = float(cf_sum.imag) / d

    # Exact count from modular DP
    final_dp = modular_dp(n, u)
    mod_count = final_dp.get((u, 0), 0)
    mod_density = mod_count / total

    mags = np.abs(mu_hat)
    nontrivial = mu_hat[1:]
    nt_mags = mags[1:]

    nt_sum = nontrivial.sum()

    print(
        f"PROGRESS ({n},{u}) done  cf_density={cf_density:.4e}  "
        f"mod_density={mod_density:.4e}  max_nt_mag={nt_mags.max():.4f}",
        file=output,
        flush=True,
    )

    return CfSpectrumResult(
        n=n,
        u=u,
        d=d,
        total_words=total,
        cf_density=cf_density,
        cf_density_imag=cf_density_imag,
        modular_dp_count=mod_count,
        modular_dp_density=mod_density,
        density_match_err=abs(cf_density - mod_density),
        max_nontrivial_mag=float(nt_mags.max()) if len(nt_mags) else 0.0,
        mean_nontrivial_mag=float(nt_mags.mean()) if len(nt_mags) else 0.0,
        rms_nontrivial_mag=float(sqrt((nt_mags**2).mean())) if len(nt_mags) else 0.0,
        nontrivial_sum_real=float(nt_sum.real),
        nontrivial_sum_imag=float(nt_sum.imag),
        magnitudes=tuple(float(x) for x in mags),
    )


def _default_rows(max_d: int = 600_000) -> list[tuple[int, int]]:
    candidates = [
        (6, 3), (8, 5), (10, 5), (11, 6), (12, 6), (13, 8),
        (16, 9), (16, 10), (19, 11), (21, 13),
    ]
    return [(n, u) for n, u in candidates if 0 < 2**n - 3**u <= max_d]


def _print_header(output: TextIO) -> None:
    print(
        "| row | D | exact | max_nt_mag | rms_nt_mag | cf_density "
        "| mod_density | match_err | nt_sum_re |",
        file=output,
    )
    print("|---|---:|---|---:|---:|---:|---:|---:|---:|", file=output)


def _print_row(res: CfSpectrumResult, output: TextIO) -> None:
    exact_mark = "Y" if res.total_words <= 500_000 else "N"
    print(
        f"| ({res.n},{res.u}) | {res.d:,} | {exact_mark} "
        f"| {res.max_nontrivial_mag:.4f} | {res.rms_nontrivial_mag:.4f} "
        f"| {res.cf_density:.4e} | {res.modular_dp_density:.4e} "
        f"| {res.density_match_err:.2e} | {res.nontrivial_sum_real:.4f} |",
        file=output,
        flush=True,
    )


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="n/u", default=None)
    parser.add_argument(
        "--max-d",
        type=int,
        default=600_000,
        help="Skip rows with D above this (CF DP memory scales with D).",
    )
    args = parser.parse_args(argv)

    from tools.survey_integer_near_cycles import parse_row

    rows = (
        [parse_row(r) for r in args.rows]
        if args.rows
        else _default_rows(max_d=args.max_d)
    )
    rows = [(n, u) for n, u in rows if 0 < 2**n - 3**u <= args.max_d]

    print(
        f"# Rho CF Spectrum  rows={len(rows)}  max_d={args.max_d:,}",
        flush=True,
    )
    _print_header(sys.stdout)

    for n, u in rows:
        res = run_cf_spectrum(n, u, output=sys.stdout)
        _print_row(res, sys.stdout)

    print("\n## Equidistribution summary", flush=True)
    print(
        "rms_nt_mag near 0 => rho nearly uniform mod D (heuristic works).\n"
        "rms_nt_mag near 1 => strong modular structure; heuristic fails.\n"
        "nt_sum_re = -1.0 for zero-candidate rows (exact cancellation).",
        flush=True,
    )


if __name__ == "__main__":
    main()
