"""Per-k CF detail for small-D rows.

For rows with D small enough to enumerate all D non-trivial characters, this
probe lists |mu_hat(k/D)|, Re, Im, and arg(mu_hat)/pi for each k = 1..D-1.

The cascade generators are 2 and 3 (all cascade deltas are 3^m * 2^p).
This probe classifies each k by:
  - whether k lies in the multiplicative orbit of 2 mod D  (<2> = {2^j mod D})
  - whether k lies in the multiplicative orbit of 3 mod D  (<3> = {3^j mod D})
  - whether k lies in their intersection or neither

Mean magnitudes for each orbit class reveal whether the cascade generator
frequencies carry systematically more or less CF power than generic k values.

If cascade-generator orbits show elevated |mu_hat|, the residue non-uniformity
is concentrated at the frequencies most "visible" to the cascade arithmetic.

Default --max-d 500 keeps tables readable.  For prime D, all four orbit classes
(2-only, 3-only, both, neither) are reported.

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


def _orbit(a: int, d: int) -> frozenset[int]:
    """Multiplicative orbit <a> in Z/dZ (all powers a^j mod d, j>=1)."""
    elems: set[int] = set()
    cur = a % d
    while cur not in elems and cur != 0:
        elems.add(cur)
        cur = (cur * a) % d
    return frozenset(elems)


@dataclass(frozen=True)
class KRecord:
    """CF value for one character index k."""

    k: int
    magnitude: float
    real_part: float
    imag_part: float
    phase_over_pi: float   # arg(mu_hat) / pi, in (-1, 1]
    in_orbit2: bool        # k in <2 mod D>
    in_orbit3: bool        # k in <3 mod D>


@dataclass(frozen=True)
class KDetailResult:
    """Per-k CF detail for one (n, u) row."""

    n: int
    u: int
    d: int
    records: tuple[KRecord, ...]
    # Peak
    peak_k: int
    peak_mag: float
    median_mag: float
    # Mean magnitude by orbit membership
    orbit2_mean_mag: float    # mean |mu_hat(k/D)| for k in <2>
    orbit3_mean_mag: float    # mean |mu_hat(k/D)| for k in <3>
    both_mean_mag: float      # k in <2> ∩ <3>
    neither_mean_mag: float   # k not in <2> ∪ <3>
    # Orbit sizes
    orbit2_size: int
    orbit3_size: int


def run_kdetail(n: int, u: int, *, output: TextIO = sys.stdout) -> KDetailResult:
    d = 2**n - 3**u
    if d <= 0:
        raise ValueError(f"D = {d} <= 0 for ({n},{u})")

    print(f"PROGRESS ({n},{u}) D={d} computing CF ...", file=output, flush=True)
    mu_hat = cf_dp(n, u)

    o2 = _orbit(2, d)
    o3 = _orbit(3, d)

    records = []
    for k in range(1, d):
        v = complex(mu_hat[k])
        mag = abs(v)
        phase = math.atan2(v.imag, v.real) / pi
        records.append(KRecord(
            k=k,
            magnitude=mag,
            real_part=float(v.real),
            imag_part=float(v.imag),
            phase_over_pi=phase,
            in_orbit2=(k in o2),
            in_orbit3=(k in o3),
        ))

    mags = [r.magnitude for r in records]
    peak_idx = max(range(len(records)), key=lambda i: records[i].magnitude)

    def _mean_mag(pred):
        vals = [r.magnitude for r in records if pred(r)]
        return sum(vals) / len(vals) if vals else 0.0

    print(f"PROGRESS ({n},{u}) D={d} done  peak_k={records[peak_idx].k}  "
          f"peak_mag={records[peak_idx].magnitude:.4f}", file=output, flush=True)

    return KDetailResult(
        n=n,
        u=u,
        d=d,
        records=tuple(records),
        peak_k=records[peak_idx].k,
        peak_mag=records[peak_idx].magnitude,
        median_mag=float(np.median(mags)),
        orbit2_mean_mag=_mean_mag(lambda r: r.in_orbit2),
        orbit3_mean_mag=_mean_mag(lambda r: r.in_orbit3),
        both_mean_mag=_mean_mag(lambda r: r.in_orbit2 and r.in_orbit3),
        neither_mean_mag=_mean_mag(lambda r: not r.in_orbit2 and not r.in_orbit3),
        orbit2_size=len(o2),
        orbit3_size=len(o3),
    )


def _print_summary(res: KDetailResult, output: TextIO) -> None:
    print(
        f"\n### ({res.n},{res.u})  D={res.d}  peak_k={res.peak_k}  "
        f"peak_mag={res.peak_mag:.4f}  median={res.median_mag:.4f}",
        file=output,
    )
    print(
        f"  orbit<2> size={res.orbit2_size}  mean_mag={res.orbit2_mean_mag:.4f}  |  "
        f"orbit<3> size={res.orbit3_size}  mean_mag={res.orbit3_mean_mag:.4f}  |  "
        f"both mean={res.both_mean_mag:.4f}  |  "
        f"neither mean={res.neither_mean_mag:.4f}",
        file=output,
        flush=True,
    )


def _print_ktable(res: KDetailResult, output: TextIO) -> None:
    print(
        "| k | |mu_hat| | Re | Im | phase/pi | <2>? | <3>? |",
        file=output,
    )
    print("|---:|---:|---:|---:|---:|:---:|:---:|", file=output)
    for r in res.records:
        print(
            f"| {r.k} | {r.magnitude:.5f} | {r.real_part:+.5f} | "
            f"{r.imag_part:+.5f} | {r.phase_over_pi:+.4f} | "
            f"{'Y' if r.in_orbit2 else ' '} | {'Y' if r.in_orbit3 else ' '} |",
            file=output,
        )
    output.flush()


def _default_rows(max_d: int = 500) -> list[tuple[int, int]]:
    candidates = [
        (6, 3), (8, 5), (10, 5), (11, 6), (12, 6), (13, 8),
    ]
    return [(n, u) for n, u in candidates if 0 < 2**n - 3**u <= max_d]


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="n/u", default=None)
    parser.add_argument("--max-d", type=int, default=500)
    parser.add_argument(
        "--no-table", action="store_true",
        help="Print summary only; skip the full per-k table.",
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
        f"# Rho CF Per-k Detail  rows={len(rows)}  max_d={args.max_d}",
        flush=True,
    )
    print(
        "| row | D | peak_k | peak_mag | median | orbit<2> mean | orbit<3> mean |",
        file=sys.stdout,
    )
    print("|---|---:|---:|---:|---:|---:|---:|", file=sys.stdout)

    for n, u in rows:
        res = run_kdetail(n, u, output=sys.stdout)
        print(
            f"| ({n},{u}) | {res.d} | {res.peak_k} | {res.peak_mag:.4f} "
            f"| {res.median_mag:.4f} | {res.orbit2_mean_mag:.4f} "
            f"| {res.orbit3_mean_mag:.4f} |",
            file=sys.stdout,
            flush=True,
        )
        if not args.no_table:
            _print_ktable(res, sys.stdout)
        else:
            _print_summary(res, sys.stdout)


if __name__ == "__main__":
    main()
