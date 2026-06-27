"""Probe the floor-phase selector exclusion condition (FC).

For each AB-eligible positive-denominator row (n, u), computes the key
objects from the GPT-5.5 normal form (trace b752e672, 2026-06-26):

    N = rho^A_min  (AB floor numerator)
    D = 2^n - 3^u  (row denominator)
    h = floor(N/D) = floor(m_A)
    r = N mod D    = frac(m_A) * D
    t = [r * 3^{-u}]_{2^ell}   where ell = n - p*
    L = ceil(11h / (100n))     (bad-set threshold)
    k = t - h
    F = 100n(tD+r) - 11(hD+r)  (condition margin, > 0 iff FC holds)

The floor-phase exclusion H_{p*} = empty iff F > 0, equivalently t >= L.

Key identities (all verified by this probe):
    aJ+ = r + tD           where a = 2^ell, J+ = [a^{-1} N]_D^+
    k    = t - h
    k   == N * 3^{-u}  mod 2^ell   (congruence identity)

Outputs
-------
--records-csv   one row per (n, u) with all computed fields

Usage
-----
  uv run python tools/probe_floor_phase_selector.py \\
      --row 89,56 --row 145,91 --row 233,147 --row 485,306 --row 1539,971 \\
      --records-csv working_data/floor_phase_selector_20260626.csv \\
      --progress-every 1
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from math import ceil, log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import (
    cycle_denominator,
    max_one_count_positive_denom,
    rho_vector,
    uniform_ab_parity_vector,
)
from tools.survey_integer_near_cycles import parse_row


# ---------------------------------------------------------------------------
# Record type
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class FloorPhaseRecord:
    """All floor-phase selector objects for one row."""

    row_n: int
    row_u: int
    v: int
    p_star: int          # AB floor-minimum phase index
    ell: int             # n - p_star (segment length)
    m_A_floor: int       # h = floor(N/D) = floor(m_A)
    r: int               # N mod D
    r_is_zero: int       # 1 if r = 0 (m_A integer)
    t: int               # [r * 3^{-u}] mod 2^ell
    L: int               # ceil(11h / 100n) — bad-set size
    k: int               # t - h (= (aJ+ - N) / D)
    k_nonneg: int        # 1 if k >= 0 (Case 1)
    t_geq_L: int         # 1 if t >= L (condition holds)
    F_positive: int      # 1 if F = 100n(tD+r) - 11(hD+r) > 0
    t_over_2ell: float   # t / 2^ell (relative position in residue space)
    L_over_2ell: float   # L / 2^ell (bad-set fraction)
    t_over_L: float      # t / max(L, 1) (margin ratio)
    congruence_ok: int   # 1 if k ≡ N * 3^{-u} (mod 2^ell) verified
    sc_holds: int        # 1 if 100n * 2^ell > 11*N (sufficient condition)


FIELDS = [f.name for f in FloorPhaseRecord.__dataclass_fields__.values()]


# ---------------------------------------------------------------------------
# Core computation
# ---------------------------------------------------------------------------


def compute_row(n: int, u: int) -> FloorPhaseRecord:
    """Compute all floor-phase selector objects for row (n, u)."""
    v = n - u
    word = uniform_ab_parity_vector(n, u)
    D = cycle_denominator(word)
    rhos = rho_vector(word)
    N = min(rhos)
    p_star = rhos.index(N)
    ell = n - p_star
    a = 1 << ell  # 2^ell

    h = N // D
    r = N - h * D

    r_is_zero = int(r == 0)

    if r == 0:
        # Special case: m_A is an integer; J+ = D
        t = 0
        k = 0 - h  # = -h, from aJ+ = aD = N + (a-h)D... actually aJ+ = aD and k = (aD-N)/D = a - h
        k = a - h
        t_val = k + h  # = a (but t is defined mod 2^ell = a, so t = 0)
        t = 0
        k = a - h  # just for display; k = (2^ell * D - N)/D = 2^ell - h
        k = k  # may be large positive
        congruence_ok = 1  # trivially (r=0 so r*3^{-u} = 0 ≡ t mod 2^ell)
    else:
        # t = [r * 3^{-u}] mod 2^ell
        inv3u = pow(3**u, -1, a)
        t = (r * inv3u) % a
        k = t - h

        # Verify k = t - h and congruence k ≡ N * 3^{-u} mod 2^ell
        # t = (N * 3^{-u} + h) mod 2^ell  =>  N * 3^{-u} mod 2^ell = (t - h) mod 2^ell = k mod 2^ell
        k_check = (N * inv3u) % a   # should equal k mod 2^ell = (t - h) mod 2^ell
        k_mod = (t - h) % a         # same as k mod 2^ell
        congruence_ok = int(k_mod == k_check)

    # L = ceil(11h / 100n)
    L = (11 * h + 100 * n - 1) // (100 * n)

    # F = 100n(tD+r) - 11(hD+r) = D(100nt - 11h) + (100n-11)r
    F = 100 * n * (t * D + r) - 11 * (h * D + r)

    # Verify aJ+ = r + tD (when r > 0)
    if r > 0:
        aJ = r + t * D
        assert aJ % a == 0, f"aJ = {aJ} not divisible by a = {a}"
        J_check = aJ // a
        assert 1 <= J_check <= D, f"J+ = {J_check} not in [1, D]"

    # Sufficient condition: 100n * 2^ell > 11N
    sc_holds = int(100 * n * a > 11 * N)

    t_over_2ell = t / a
    L_over_2ell = L / a if a > 0 else 0.0
    t_over_L = t / L if L > 0 else float("inf")

    return FloorPhaseRecord(
        row_n=n,
        row_u=u,
        v=v,
        p_star=p_star,
        ell=ell,
        m_A_floor=h,
        r=r,
        r_is_zero=r_is_zero,
        t=t,
        L=L,
        k=k,
        k_nonneg=int(k >= 0),
        t_geq_L=int(t >= L),
        F_positive=int(F > 0),
        t_over_2ell=t_over_2ell,
        L_over_2ell=L_over_2ell,
        t_over_L=t_over_L,
        congruence_ok=congruence_ok,
        sc_holds=sc_holds,
    )


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    """Run the floor-phase selector probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--row", action="append", type=parse_row,
        help="Row as n,u.  Repeatable.  Default: Beatty convergent rows.",
    )
    parser.add_argument(
        "--auto-convergents", action="store_true",
        help="Auto-generate Beatty convergent rows up to --max-n.",
    )
    parser.add_argument("--max-n", type=int, default=500)
    parser.add_argument("--progress-every", type=int, default=1)
    parser.add_argument("--records-csv", type=Path)
    args = parser.parse_args()

    if args.row:
        rows = list(args.row)
    else:
        # Default: Beatty convergent rows for log2(3) and a stress selection
        rows = [(13,8),(34,21),(65,41),(89,56),(145,91),(233,147),(485,306),(1539,971)]
        if args.auto_convergents:
            # Add all AB-eligible rows up to max_n
            for n in range(4, args.max_n + 1):
                u = max_one_count_positive_denom(n)
                if u > 0:
                    rows.append((n, u))

    records: list[FloorPhaseRecord] = []
    violations = 0

    for idx, (n, u) in enumerate(rows):
        rec = compute_row(n, u)
        records.append(rec)

        if not rec.F_positive:
            violations += 1
            print(
                f"  VIOLATION: row ({n},{u}) F<=0, t={rec.t}, L={rec.L}",
                file=sys.stderr,
            )

        if args.progress_every and (idx + 1) % args.progress_every == 0:
            print(
                f"  ({n:6},{u:4})  p*={rec.p_star:4}  h={rec.m_A_floor:6}  "
                f"t={rec.t}  L={rec.L}  "
                f"k={'>=0' if rec.k_nonneg else f'={rec.k}'}  "
                f"F>0={rec.F_positive}",
                file=sys.stderr,
                flush=True,
            )

    if args.records_csv is not None:
        with args.records_csv.open("w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(FIELDS)
            for rec in records:
                w.writerow([getattr(rec, f) for f in FIELDS])
        print(f"wrote {len(records)} rows -> {args.records_csv}", file=sys.stderr)

    # Console summary
    print(
        f"\nFINAL  rows={len(records)}  violations={violations}  "
        f"all_pass={violations == 0}",
        file=sys.stderr,
    )
    if violations == 0:
        print("ALL ROWS: floor-phase selector exclusion verified (FC holds).", file=sys.stderr)
    else:
        print("FAILURES FOUND.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
