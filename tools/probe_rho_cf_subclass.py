"""CF spectrum restricted to structured word subclasses.

For a fixed (n, u) row, the full CF is the average of e^{2πikρ/D} over all
C(n,u) words.  This probe restricts that average to three structured subsets:

  HIGH_FLOOR   – words whose ρ value exceeds the median (top half of ρ range)
  SINGLETON    – words with no two 1-bits adjacent (maximum spacing constraint)
  RUN_PROFILE  – words where all runs of 1s have the same length (uniformly
                  spaced 1-blocks)

For each subclass the probe computes the conditional CF
  μ̂_S(k/D) = (1/|S|) Σ_{b in S} e^{2πik·ρ(b)/D}
and reports max |μ̂_S|, rms |μ̂_S|, conditional density P_S(D|ρ), and the
ratio rms_S / rms_full.

Motivation: if a structured subclass concentrates CF mass at specific k values
differently from the full ensemble, the obstruction is geometrically concentrated
within that structural slice.

PROGRESS {step}/{total} emitted per subclass.
"""
# ruff: noqa: E402
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from math import comb, pi
from typing import TextIO

import numpy as np

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_rho_cf_spectrum import cf_dp

# ---------------------------------------------------------------------------
# Word enumeration and ρ computation
# ---------------------------------------------------------------------------

def _rho_of_word(bits: list[int]) -> int:
    """Compute ρ for a binary word given as positions of 1s (ascending).

    bits: list of bit positions (0-indexed from right/LSB) where the word has 1s.
    The word has n = max_pos + 1 total positions and u = len(bits) ones.
    ρ(b) = sum_{k=0}^{u-1} 3^{u-1-k} * 2^{p_k}  where p_0 < p_1 < ... < p_{u-1}.
    """
    u = len(bits)
    rho = 0
    for k, p in enumerate(sorted(bits)):
        rho += 3 ** (u - 1 - k) * (1 << p)
    return rho


def _enumerate_words(n: int, u: int) -> list[tuple[int, list[int]]]:
    """Enumerate all C(n,u) words, returning (rho, one_positions) pairs."""
    from itertools import combinations
    words = []
    for positions in combinations(range(n), u):
        rho = _rho_of_word(list(positions))
        words.append((rho, list(positions)))
    return words


# ---------------------------------------------------------------------------
# Subclass predicates
# ---------------------------------------------------------------------------

def _is_singleton_run(positions: list[int]) -> bool:
    """No two 1-bit positions are adjacent (all runs of 1s have length 1)."""
    sorted_pos = sorted(positions)
    for i in range(len(sorted_pos) - 1):
        if sorted_pos[i + 1] == sorted_pos[i] + 1:
            return False
    return True


def _max_run_length(positions: list[int]) -> int:
    """Length of the longest run of consecutive 1-bit positions."""
    if not positions:
        return 0
    sorted_pos = sorted(positions)
    max_run = cur_run = 1
    for i in range(1, len(sorted_pos)):
        if sorted_pos[i] == sorted_pos[i - 1] + 1:
            cur_run += 1
            max_run = max(max_run, cur_run)
        else:
            cur_run = 1
    return max_run


def _all_runs_equal_length(positions: list[int]) -> bool:
    """All runs of 1-bit positions have the same length (uniform run profile)."""
    if not positions:
        return True
    sorted_pos = sorted(positions)
    # Split into runs
    runs = []
    cur = [sorted_pos[0]]
    for i in range(1, len(sorted_pos)):
        if sorted_pos[i] == sorted_pos[i - 1] + 1:
            cur.append(sorted_pos[i])
        else:
            runs.append(len(cur))
            cur = [sorted_pos[i]]
    runs.append(len(cur))
    return len(set(runs)) == 1


# ---------------------------------------------------------------------------
# CF computation for a subclass
# ---------------------------------------------------------------------------

def _cf_for_words(
    rho_values: list[int],
    d: int,
) -> np.ndarray:
    """Compute the CF vector μ̂_S(k/D) = mean_{ρ in S} e^{2πikρ/D} for k=0..D-1."""
    if not rho_values:
        return np.zeros(d, dtype=np.complex128)
    k_arr = np.arange(d, dtype=np.int64)
    acc = np.zeros(d, dtype=np.complex128)
    for rho in rho_values:
        phases = np.exp(2j * pi * (k_arr * (rho % d)) / d)
        acc += phases
    return acc / len(rho_values)


# ---------------------------------------------------------------------------
# Result types
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class SubclassCfResult:
    """CF statistics for one subclass of words."""

    label: str
    size: int               # |S|
    total: int              # C(n, u)
    fraction: float         # |S| / C(n, u)
    max_nontrivial_mag: float
    rms_nontrivial_mag: float
    cf_density: float       # P_S(D | ρ) = Re[Σ_k μ̂_S(k/D)] / D
    exact_count: int        # words in S with D | ρ
    exact_density: float    # exact_count / |S|  (conditional)
    rms_ratio: float        # rms_S / rms_full (1.0 = same concentration as ensemble)


@dataclass(frozen=True)
class SubclassResult:
    """CF subclass analysis for one (n, u) row."""

    n: int
    u: int
    d: int
    total: int
    full_rms: float
    subclasses: tuple[SubclassCfResult, ...]


# ---------------------------------------------------------------------------
# Main probe
# ---------------------------------------------------------------------------

def run_cf_subclass(
    n: int,
    u: int,
    *,
    output: TextIO = sys.stdout,
) -> SubclassResult:
    d = 2**n - 3**u
    if d <= 0:
        raise ValueError(f"D = {d} <= 0 for ({n},{u})")

    total = comb(n, u)
    print(f"PROGRESS ({n},{u}) D={d} enumerating {total} words ...",
          file=output, flush=True)

    words = _enumerate_words(n, u)
    all_rhos = [rho for rho, _ in words]
    median_rho = float(np.median(all_rhos))

    print(f"PROGRESS ({n},{u}) computing full CF ...", file=output, flush=True)
    mu_hat_full = cf_dp(n, u)
    full_mags_sq = np.abs(mu_hat_full[1:])**2
    full_rms = float(np.sqrt(full_mags_sq.mean()))

    subclass_defs: list[tuple[str, list[int]]] = []

    # HIGH_FLOOR: ρ > median
    high_floor = [rho for rho, _ in words if rho > median_rho]
    subclass_defs.append(("HIGH_FLOOR", high_floor))

    # SINGLETON: no adjacent 1-bits
    singleton = [rho for rho, pos in words if _is_singleton_run(pos)]
    subclass_defs.append(("SINGLETON", singleton))

    # RUN_PROFILE: all runs same length
    run_profile = [rho for rho, pos in words if _all_runs_equal_length(pos)]
    subclass_defs.append(("RUN_PROFILE", run_profile))

    results = []
    for idx, (label, rho_list) in enumerate(subclass_defs):
        print(
            f"PROGRESS ({n},{u}) subclass {idx+1}/{len(subclass_defs)} "
            f"{label} size={len(rho_list)} ...",
            file=output,
            flush=True,
        )
        mu_hat_s = _cf_for_words(rho_list, d)
        nontrivial = mu_hat_s[1:]
        mags = np.abs(nontrivial)
        max_mag = float(mags.max()) if len(mags) > 0 else 0.0
        rms_s = float(np.sqrt((mags**2).mean())) if len(mags) > 0 else 0.0
        cf_density = float(mu_hat_s.real.sum()) / d
        exact_count = sum(1 for rho in rho_list if rho % d == 0)
        exact_density = exact_count / len(rho_list) if rho_list else 0.0
        rms_ratio = rms_s / full_rms if full_rms > 0 else 0.0
        results.append(SubclassCfResult(
            label=label,
            size=len(rho_list),
            total=total,
            fraction=len(rho_list) / total,
            max_nontrivial_mag=max_mag,
            rms_nontrivial_mag=rms_s,
            cf_density=cf_density,
            exact_count=exact_count,
            exact_density=exact_density,
            rms_ratio=rms_ratio,
        ))

    return SubclassResult(
        n=n,
        u=u,
        d=d,
        total=total,
        full_rms=full_rms,
        subclasses=tuple(results),
    )


def _default_rows() -> list[tuple[int, int]]:
    candidates = [
        (6, 3), (8, 5), (10, 5), (11, 6), (12, 6),
    ]
    return [(n, u) for n, u in candidates if 0 < 2**n - 3**u]


def _print_header(output: TextIO) -> None:
    print(
        "| row | D | subclass | size | frac | max_mag | rms | cf_dens | exact_dens | rms_ratio |",
        file=output,
    )
    print("|---|---:|---|---:|---:|---:|---:|---:|---:|---:|", file=output)


def _print_subclass(n: int, u: int, d: int, sc: SubclassCfResult, output: TextIO) -> None:
    print(
        f"| ({n},{u}) | {d} | {sc.label} | {sc.size} | {sc.fraction:.3f} "
        f"| {sc.max_nontrivial_mag:.4f} | {sc.rms_nontrivial_mag:.4f} "
        f"| {sc.cf_density:.4e} | {sc.exact_density:.4e} | {sc.rms_ratio:.3f} |",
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

    print(f"# Rho CF Subclass Analysis  rows={len(rows)}", flush=True)
    _print_header(sys.stdout)

    for n, u in rows:
        res = run_cf_subclass(n, u, output=sys.stdout)
        for sc in res.subclasses:
            _print_subclass(n, u, res.d, sc, sys.stdout)

    print(
        "\n## Notes\n"
        "rms_ratio > 1: subclass is more CF-concentrated than the full ensemble.\n"
        "rms_ratio < 1: subclass is more CF-dispersed (closer to uniform on Z/DZ).\n"
        "cf_density: CF-predicted P_S(D|ρ); should match exact_density if CF sum exact.",
        flush=True,
    )


if __name__ == "__main__":
    main()
