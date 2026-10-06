"""Quantitative equidistribution of rho mod D: full-DP and sampling modes.

Two formulas are being tested across all row scales:

  (A) rms ≈ 1/√C(n,u)
      The non-trivial CF rms matches the random-phase noise floor for C
      independent uniform draws from Z/DZ.

  (B) occupied fraction ≈ 1 - exp(-K/D)
      For a sample of K words, the fraction of distinct residue classes
      visited follows the Poisson coupon-collector formula — as if each word
      dropped its residue uniformly at random.

  (C) collision rate ≈ 1/C(n,u)   [sampling mode]
      The empirical probability that two random words share the same rho mod D
      matches 1/C, which is Σ_r p_r^2 under the uniform model.

Modes:
  --mode full    Run CF DP (exact rms) + modular DP (exact count) per row.
                 Use for rows with D ≲ 4M.
  --mode sample  Sample K words at multiple K values; test (B) and (C).
                 Scales to any row size; does not require the CF DP.
  --mode both    Run both modes (default for small D, sampling-only for large D).

For multi-hour runs use --full-rows and --sample-rows with large row lists.

PROGRESS {step}/{total} emitted per row/mode.
"""
# ruff: noqa: E402
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from math import comb, exp, sqrt
from typing import TextIO

import numpy as np

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()


# ---------------------------------------------------------------------------
# Fast modular rho sampler
# ---------------------------------------------------------------------------

def _sample_residues(
    n: int,
    u: int,
    d: int,
    k_samples: int,
    rng: np.random.Generator,
) -> np.ndarray:
    """Draw k_samples random weight-u words and return their rho mod D values.

    rho(b) = sum_{k=0}^{u-1} 3^{u-1-k} * 2^{p_k}  computed modulo D.
    """
    pow3 = [pow(3, u - 1 - k, d) for k in range(u)]
    pow2 = [pow(2, p, d) for p in range(n)]

    out = np.empty(k_samples, dtype=np.int64)
    for i in range(k_samples):
        positions = np.sort(rng.choice(n, u, replace=False))
        r = 0
        for ki, p in enumerate(positions):
            r = (r + pow3[ki] * pow2[p]) % d
        out[i] = r
    return out


# ---------------------------------------------------------------------------
# Result types
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class FullDpResult:
    """Full-DP row result: exact rms and Parseval check."""
    n: int
    u: int
    d: int
    total: int          # C(n,u)
    rms: float          # sqrt(mean |mu_hat(k/D)|^2) for k=1..D-1
    rms_pred: float     # 1/sqrt(C)
    rms_ratio: float    # rms / rms_pred
    parseval_err: float
    exact_count: int    # words with D | rho
    is_zero_row: bool


@dataclass(frozen=True)
class KSampleResult:
    """Occupancy and collision statistics for one (row, K) pair."""
    n: int
    u: int
    d: int
    total: int          # C(n,u)
    k_drawn: int        # actual sample size
    # Poisson occupancy
    occupied: int
    occupied_frac: float
    poisson_pred: float     # 1 - exp(-K/D)
    poisson_err: float      # |observed - predicted| (fraction)
    # Collision
    collisions: int         # pairs (i,j) with rho_i ≡ rho_j mod D
    collision_rate: float   # collisions / C(K,2)
    collision_pred: float   # 1/C + 1/D (correct E[Σ p_r²] under uniform model)
    collision_ratio: float  # collision_rate / collision_pred


@dataclass(frozen=True)
class SamplingResult:
    """Sampling results for one row at multiple K values."""
    n: int
    u: int
    d: int
    total: int
    k_results: tuple[KSampleResult, ...]


# ---------------------------------------------------------------------------
# Full-DP analysis
# ---------------------------------------------------------------------------

def run_full_dp(n: int, u: int, *, output: TextIO = sys.stdout) -> FullDpResult:
    from tools.probe_rho_cf_spectrum import cf_dp
    from tools.probe_rho_modular_dp import modular_dp

    d = 2**n - 3**u
    if d <= 0:
        raise ValueError(f"D={d} <= 0")
    total = comb(n, u)

    print(f"PROGRESS ({n},{u}) D={d:,} CF DP ...", file=output, flush=True)
    mu_hat = cf_dp(n, u)
    mags_sq = np.abs(mu_hat)**2
    nontrivial_sq = mags_sq[1:]
    rms = float(np.sqrt(nontrivial_sq.mean()))
    parseval_lhs = float(mags_sq.sum()) / d

    print(f"PROGRESS ({n},{u}) D={d:,} modular DP ...", file=output, flush=True)
    dp = modular_dp(n, u)
    exact = dp.get((u, 0), 0)
    counts = np.array([dp.get((u, r), 0) for r in range(d)], dtype=np.float64) / total
    parseval_rhs = float((counts**2).sum())

    rms_pred = 1.0 / sqrt(total)
    return FullDpResult(
        n=n, u=u, d=d, total=total,
        rms=rms, rms_pred=rms_pred, rms_ratio=rms / rms_pred,
        parseval_err=abs(parseval_lhs - parseval_rhs),
        exact_count=exact, is_zero_row=(exact == 0),
    )


# ---------------------------------------------------------------------------
# Sampling analysis
# ---------------------------------------------------------------------------

def run_sampling(
    n: int,
    u: int,
    k_values: list[int],
    *,
    seed: int = 42,
    output: TextIO = sys.stdout,
) -> SamplingResult:
    d = 2**n - 3**u
    if d <= 0:
        raise ValueError(f"D={d} <= 0")
    total = comb(n, u)

    # Poisson independence assumption requires K << C.  Skip K > C/5.
    max_k_poisson = max(1, total // 5)
    valid_ks = [k for k in k_values if k <= max_k_poisson]
    if not valid_ks:
        print(
            f"PROGRESS ({n},{u}) D={d:,} C={total:,} "
            f"all K > C/5={max_k_poisson} — skipping sampling.",
            file=output, flush=True,
        )
        return SamplingResult(n=n, u=u, d=d, total=total, k_results=())

    max_k = max(valid_ks)
    print(
        f"PROGRESS ({n},{u}) D={d:,} C={total:,} sampling up to K={max_k:,} "
        f"(K≤C/5={max_k_poisson}) ...",
        file=output, flush=True,
    )
    rng = np.random.default_rng(seed)
    residues = _sample_residues(n, u, d, max_k, rng)

    k_results = []
    for k in sorted(valid_ks):
        r_k = residues[:k]
        occupied = len(set(r_k.tolist()))
        occ_frac = occupied / d
        poisson = 1.0 - exp(-k / d)
        poisson_err = abs(occ_frac - poisson)

        # Count collisions efficiently via value_counts
        _, counts_arr = np.unique(r_k, return_counts=True)
        colls = int(np.sum(counts_arr * (counts_arr - 1) // 2))
        pairs = k * (k - 1) // 2
        rate = colls / pairs if pairs > 0 else 0.0
        # Correct collision prediction: E[Σ p_r²] = 1/C + 1/D under uniform model
        pred_c = 1.0 / total + 1.0 / d

        k_results.append(KSampleResult(
            n=n, u=u, d=d, total=total,
            k_drawn=k,
            occupied=occupied,
            occupied_frac=occ_frac,
            poisson_pred=poisson,
            poisson_err=poisson_err,
            collisions=colls,
            collision_rate=rate,
            collision_pred=pred_c,
            collision_ratio=rate / pred_c if pred_c > 0 else 0.0,
        ))
        print(
            f"  K={k:>8,}  occ={occ_frac*100:.2f}% (pred {poisson*100:.2f}%)  "
            f"colls={colls}  rate={rate:.3e} (pred={pred_c:.3e})",
            file=output, flush=True,
        )

    return SamplingResult(n=n, u=u, d=d, total=total, k_results=tuple(k_results))


# ---------------------------------------------------------------------------
# Default row sets
# ---------------------------------------------------------------------------

_FULL_DP_ROWS_DEFAULT = [
    # Prior rows (small D)
    (6, 3), (8, 5), (10, 5), (11, 6), (12, 6), (13, 8),
    (15, 9), (16, 9), (16, 10), (17, 10), (18, 11), (19, 11),
    (20, 12), (21, 13),
    # New large rows
    (22, 13), (23, 14), (24, 15),
]

_FULL_DP_ROWS_LARGE = [
    (22, 13), (23, 14), (24, 15), (27, 17),   # D up to ~5M; (27,17) needs ~3GB RAM
]

_SAMPLE_ROWS_DEFAULT = [
    # Full range along near-critical line; C/D ≈ 0.1-2
    (8, 5), (13, 8), (16, 9), (19, 11), (21, 13),
    (22, 13), (24, 15), (27, 17),
    (29, 18), (32, 20), (35, 22),
]

_K_VALUES_DEFAULT = [1_000, 5_000, 20_000, 100_000, 500_000]


# ---------------------------------------------------------------------------
# Printing
# ---------------------------------------------------------------------------

def _print_full_header(output: TextIO) -> None:
    print(
        "| row | D | zero? | C(n,u) | rms | 1/√C | ratio | parseval_err |",
        file=output,
    )
    print("|---|---:|:---:|---:|---:|---:|---:|---:|", file=output)


def _print_full_row(res: FullDpResult, output: TextIO) -> None:
    print(
        f"| ({res.n},{res.u}) | {res.d:,} | {'Y' if res.is_zero_row else 'N'} "
        f"| {res.total:,} | {res.rms:.5e} | {res.rms_pred:.5e} "
        f"| {res.rms_ratio:.3f} | {res.parseval_err:.2e} |",
        file=output, flush=True,
    )


def _print_sample_header(output: TextIO) -> None:
    print(
        "| row | D | C(n,u) | K | occ_obs% | occ_pred% | poisson_err | "
        "coll_rate | coll_pred_C | coll_ratio |",
        file=output,
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|", file=output)


def _print_sample_row(res: KSampleResult, output: TextIO) -> None:
    print(
        f"| ({res.n},{res.u}) | {res.d:,} | {res.total:,} | {res.k_drawn:,} "
        f"| {res.occupied_frac*100:.2f}% | {res.poisson_pred*100:.2f}% "
        f"| {res.poisson_err*100:.2f}pp | {res.collision_rate:.3e} "
        f"| {res.collision_pred:.3e} | {res.collision_ratio:.3f} |",
        file=output, flush=True,
    )


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> None:  # noqa: C901
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mode", choices=["full", "sample", "both"], default="both",
    )
    parser.add_argument("--full-rows", nargs="+", metavar="n,u", default=None)
    parser.add_argument("--sample-rows", nargs="+", metavar="n,u", default=None)
    parser.add_argument(
        "--large", action="store_true",
        help="Add (27,17) to full-DP rows (needs ~3GB RAM).",
    )
    parser.add_argument(
        "--k-values", nargs="+", type=int,
        default=_K_VALUES_DEFAULT, metavar="K",
    )
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args(argv)

    from tools.survey_integer_near_cycles import parse_row

    if args.full_rows:
        full_rows = [parse_row(r) for r in args.full_rows]
    else:
        base = _FULL_DP_ROWS_DEFAULT if args.mode in ("full", "both") else []
        if args.large:
            base = _FULL_DP_ROWS_LARGE
        full_rows = [(n, u) for n, u in base if 0 < 2**n - 3**u]

    if args.sample_rows:
        sample_rows = [parse_row(r) for r in args.sample_rows]
    else:
        sample_rows = [(n, u) for n, u in _SAMPLE_ROWS_DEFAULT if 0 < 2**n - 3**u]

    k_values = args.k_values

    print(
        f"# Rho Equidistribution  mode={args.mode}  seed={args.seed}\n"
        f"Testing: rms≈1/√C  and  occupied≈1−exp(−K/D)  and  coll_rate≈1/C\n",
        flush=True,
    )

    if args.mode in ("full", "both") and full_rows:
        print(f"\n## Full-DP Results  rows={len(full_rows)}", flush=True)
        _print_full_header(sys.stdout)
        for n, u in full_rows:
            try:
                res = run_full_dp(n, u, output=sys.stdout)
                _print_full_row(res, sys.stdout)
            except MemoryError:
                print(f"| ({n},{u}) | — | — | OOM | — | — | — | — |", flush=True)

    if args.mode in ("sample", "both") and sample_rows:
        print(f"\n## Sampling Results  rows={len(sample_rows)}  k_values={k_values}",
              flush=True)
        _print_sample_header(sys.stdout)
        for n, u in sample_rows:
            try:
                res = run_sampling(n, u, k_values, seed=args.seed, output=sys.stdout)
                for kr in res.k_results:
                    _print_sample_row(kr, sys.stdout)
            except Exception as exc:
                print(f"  ({n},{u}) ERROR: {exc}", file=sys.stdout, flush=True)

    print(
        "\n## Key predictions\n"
        "rms ratio ≈ 0.95:  rms is 5% below random-phase floor (zero-residue excluded).\n"
        "poisson_err < 3pp: occupancy within 3 percentage points of 1−exp(−K/D).\n"
        "coll_ratio ≈ 1.0:  collision rate matches 1/C (Σp_r²≈1/C+1/D≈1/C for C<D).",
        flush=True,
    )


if __name__ == "__main__":
    main()
