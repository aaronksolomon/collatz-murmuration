"""Probe D1 cap-endpoint dominance and the normalized-height invariant.

For each row and entrance position B, this probe checks the D1 claim that the
AB floor-minimum cap endpoint dominates all competing constraint endpoints.

GPT-5.5 review (trace edf6b52e, 2026-06-25) reduced D1 to two scalar families.
For primary cap phase p (where A_p = m_A, i.e. h_p = 0) and competitor i:

  Transport-collapse identity:  Omega = (A_t + b_t) / a_t  for all t
  Order residual:    h_i + (a_p - a_i) * theta_p  >= 0
  Center residual:   sigma * m_A + (a_p - a_i) * theta_p  >= 0
  Floor residual:    m_A - a_p * theta_p  >= f * m_A

Where theta_p = {hat_U_p} in [0,1) is the fractional part of the cap endpoint
and sigma = C_AB / n.  When h_p = 0 all three are trivially non-negative.

The probe verifies this for many (row, entrance) pairs and also computes the
normalized-height ratio h_t/a_t for all phases to characterise the invariant
h_p/a_p <= h_i/a_i that would be needed for near-floor primary phases.

Outputs
-------
--records-csv     one row per (row, entrance, competitor) triple
--summary-csv     one aggregated row per (row, entrance)

Usage example
-------------
  uv run python tools/probe_d1_cap_endpoint_dominance.py \\
      --row 89,56 --row 145,91 --row 233,147 --row 485,306 --row 1539,971 \\
      --entrance-stride 1 \\
      --records-csv working_data/d1_dominance_records.csv \\
      --summary-csv working_data/d1_dominance_summary.csv \\
      --progress-every 10
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass, fields
from fractions import Fraction
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import (
    cycle_denominator,
    rho_vector,
    uniform_ab_parity_vector,
)
from tools.probe_l5_adversarial_cap_residue import (
    TransportDatum,
    affine_data,
    transport_data_to_entrance_fast,
)
from tools.survey_integer_near_cycles import parse_row


# ---------------------------------------------------------------------------
# Record types
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CompetitorRecord:
    """One (row, entrance, competitor) triple with D1 residual diagnostics."""

    row_n: int
    row_u: int
    entrance: int
    phase_p: int           # primary cap phase (AB floor minimum, h_p = 0)
    phase_i: int           # competing phase
    h_p: float             # height of primary phase above AB floor (= 0.0)
    h_i: float             # height of competitor above AB floor
    a_p: float             # transport slope of primary phase to entrance
    a_i: float             # transport slope of competitor to entrance
    theta_p: float         # fractional part of cap endpoint hat_U_p
    omega: float           # A_b = AB coordinate at entrance
    sigma_mA: float        # C_AB / n * m_A (center-family tolerance)
    omega_error: float     # |Omega_i - Omega_p| (identity check, should be 0)
    order_residual: float  # h_i + (a_p - a_i)*theta_p  (>= 0 required)
    center_residual: float # sigma_mA + (a_p-a_i)*theta_p  (>= 0 required)
    floor_residual: float  # m_A*(1-f) - a_p*theta_p  (>= 0 required)
    nh_ratio_p: float      # h_p / a_p (normalized height of primary)
    nh_ratio_i: float      # h_i / a_i (normalized height of competitor)
    nh_invariant: float    # h_i/a_i - h_p/a_p (>= 0 claimed)
    order_pass: int        # 1 if order_residual >= 0
    center_pass: int       # 1 if center_residual >= 0
    floor_pass: int        # 1 if floor_residual >= 0
    nh_pass: int           # 1 if h_i/a_i >= h_p/a_p
    all_pass: int          # 1 if all four checks pass


@dataclass(frozen=True)
class EntranceSummary:
    """Aggregated D1 status for one (row, entrance) pair."""

    row_n: int
    row_u: int
    entrance: int
    phase_p: int
    n_competitors: int
    omega: float
    theta_p: float
    sigma_mA: float
    order_violations: int
    center_violations: int
    floor_violations: int
    nh_violations: int
    min_order_residual: float
    min_center_residual: float
    min_floor_residual: float
    min_nh_invariant: float
    omega_max_error: float
    all_pass: int


# ---------------------------------------------------------------------------
# Core computation
# ---------------------------------------------------------------------------

C_AB = Fraction(10)
FLOOR_GATE = Fraction(3, 20)   # f = 0.15


def scan_entrance(
    *,
    row: tuple[int, int],
    word: tuple[int, ...],
    profile: tuple[Fraction, ...],
    m_A: Fraction,
    denominator: int,
    entrance: int,
    progress_every: int,
    writer_records: csv.writer | None,
) -> EntranceSummary:
    """Compute D1 residuals for all competitors at one entrance position."""
    n, u = row
    sigma_mA = C_AB * m_A / n

    # Transport data from each phase to the entrance.
    transports: tuple[TransportDatum, ...] = transport_data_to_entrance_fast(
        word, entrance=entrance
    )
    affines: tuple[tuple[Fraction, Fraction], ...] = affine_data(transports)
    # affines[t] = (a_t, intercept_t) where q_t(x) = a_t * x + intercept_t
    # intercept_t = -b_t  (in the notation of the GPT-5.5 review)

    heights = tuple(A - m_A for A in profile)

    # Primary cap phase: exact AB floor minimum (h_p = 0).
    phase_p = next(t for t, h in enumerate(heights) if h == 0)

    a_p_frac, ic_p = affines[phase_p]      # ic_p = -b_p
    b_p_frac = -ic_p

    # Omega = (A_p + b_p) / a_p  (should equal A_b = profile[entrance])
    omega_frac = (profile[phase_p] + b_p_frac) / a_p_frac
    omega_expected = profile[entrance]

    # Cap endpoint: hat_U_p = Omega (since h_p = 0 => A_p = m_A => hat_U_p = Omega)
    hat_U_p = omega_frac
    floor_m_p = int(hat_U_p)   # floor of cap endpoint
    theta_p_frac = hat_U_p - floor_m_p

    # Competitors: all phases i != phase_p with a_i < a_p.
    records: list[CompetitorRecord] = []
    for i, (a_i_frac, ic_i) in enumerate(affines):
        if i == phase_p:
            continue
        if a_i_frac >= a_p_frac:
            continue   # not a competitor (slope not smaller)

        b_i_frac = -ic_i
        h_i_frac = heights[i]

        # Omega identity check for phase i.
        omega_i = (profile[i] + b_i_frac) / a_i_frac
        omega_err = abs(omega_i - omega_frac)

        # D1 residuals (GPT-5.5 formulas, h_p = 0).
        order_res = h_i_frac + (a_p_frac - a_i_frac) * theta_p_frac
        center_res = sigma_mA + (a_p_frac - a_i_frac) * theta_p_frac
        floor_res = m_A * (1 - FLOOR_GATE) - a_p_frac * theta_p_frac

        # Normalized-height invariant: h_i/a_i - h_p/a_p = h_i/a_i (h_p=0).
        nh_i = h_i_frac / a_i_frac
        nh_p = Fraction(0)       # h_p = 0 always for primary
        nh_inv = nh_i - nh_p    # >= 0 iff invariant holds

        rec = CompetitorRecord(
            row_n=n,
            row_u=u,
            entrance=entrance,
            phase_p=phase_p,
            phase_i=i,
            h_p=0.0,
            h_i=float(h_i_frac),
            a_p=float(a_p_frac),
            a_i=float(a_i_frac),
            theta_p=float(theta_p_frac),
            omega=float(omega_frac),
            sigma_mA=float(sigma_mA),
            omega_error=float(omega_err),
            order_residual=float(order_res),
            center_residual=float(center_res),
            floor_residual=float(floor_res),
            nh_ratio_p=0.0,
            nh_ratio_i=float(nh_i),
            nh_invariant=float(nh_inv),
            order_pass=int(order_res >= 0),
            center_pass=int(center_res >= 0),
            floor_pass=int(floor_res >= 0),
            nh_pass=int(nh_inv >= 0),
            all_pass=int(order_res >= 0 and center_res >= 0 and floor_res >= 0 and nh_inv >= 0),
        )
        records.append(rec)

    if writer_records is not None and records:
        for rec in records:
            writer_records.writerow([getattr(rec, f.name) for f in fields(rec)])

    n_comp = len(records)
    if n_comp == 0:
        return EntranceSummary(
            row_n=n, row_u=u, entrance=entrance, phase_p=phase_p,
            n_competitors=0, omega=float(omega_frac), theta_p=float(theta_p_frac),
            sigma_mA=float(sigma_mA),
            order_violations=0, center_violations=0, floor_violations=0, nh_violations=0,
            min_order_residual=float("inf"), min_center_residual=float("inf"),
            min_floor_residual=float("inf"), min_nh_invariant=float("inf"),
            omega_max_error=0.0, all_pass=1,
        )

    order_viol = sum(1 for r in records if r.order_residual < 0)
    center_viol = sum(1 for r in records if r.center_residual < 0)
    floor_viol = sum(1 for r in records if r.floor_residual < 0)
    nh_viol = sum(1 for r in records if r.nh_invariant < 0)
    min_ord = min(r.order_residual for r in records)
    min_cen = min(r.center_residual for r in records)
    min_flo = min(r.floor_residual for r in records)
    min_nh = min(r.nh_invariant for r in records)
    max_omega_err = max(r.omega_error for r in records)
    all_p = int(order_viol == 0 and center_viol == 0 and floor_viol == 0 and nh_viol == 0)

    return EntranceSummary(
        row_n=n, row_u=u, entrance=entrance, phase_p=phase_p,
        n_competitors=n_comp, omega=float(omega_frac), theta_p=float(theta_p_frac),
        sigma_mA=float(sigma_mA),
        order_violations=order_viol, center_violations=center_viol,
        floor_violations=floor_viol, nh_violations=nh_viol,
        min_order_residual=min_ord, min_center_residual=min_cen,
        min_floor_residual=min_flo, min_nh_invariant=min_nh,
        omega_max_error=max_omega_err, all_pass=all_p,
    )


def scan_row(
    row: tuple[int, int],
    *,
    entrance_stride: int,
    progress_every: int,
    writer_records: csv.writer | None,
) -> list[EntranceSummary]:
    """Run D1 probe over all entrance positions for one row."""
    n, u = row
    word = uniform_ab_parity_vector(n, u)
    denominator = cycle_denominator(word)
    rhos = rho_vector(word)
    profile = tuple(Fraction(r, denominator) for r in rhos)
    m_A = min(profile)

    summaries = []
    entrances = range(0, n, max(1, entrance_stride))
    total = len(entrances)

    print(
        f"row ({n},{u})  D={denominator}  n_phases={n}  entrances={total}",
        file=sys.stderr,
        flush=True,
    )

    for done, entrance in enumerate(entrances):
        summary = scan_entrance(
            row=row,
            word=word,
            profile=profile,
            m_A=m_A,
            denominator=denominator,
            entrance=entrance,
            progress_every=progress_every,
            writer_records=writer_records,
        )
        summaries.append(summary)

        if progress_every and (done + 1) % progress_every == 0:
            viol_total = (
                summary.order_violations + summary.center_violations
                + summary.floor_violations + summary.nh_violations
            )
            print(
                f"  entrance={entrance:5d}/{n}  competitors={summary.n_competitors}"
                f"  violations={viol_total}  min_nh={summary.min_nh_invariant:.4g}",
                file=sys.stderr,
                flush=True,
            )

    total_viol = sum(
        s.order_violations + s.center_violations + s.floor_violations + s.nh_violations
        for s in summaries
    )
    all_pass = all(s.all_pass for s in summaries)
    print(
        f"  done  total_violations={total_viol}  all_pass={all_pass}",
        file=sys.stderr,
        flush=True,
    )
    return summaries


# ---------------------------------------------------------------------------
# CSV writers
# ---------------------------------------------------------------------------

RECORD_FIELDS = [f.name for f in fields(CompetitorRecord)]
SUMMARY_FIELDS = [f.name for f in fields(EntranceSummary)]


def write_summaries(path: Path, summaries: list[EntranceSummary]) -> None:
    with path.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(SUMMARY_FIELDS)
        for s in summaries:
            w.writerow([getattr(s, f) for f in SUMMARY_FIELDS])
    print(f"wrote {len(summaries)} summary rows -> {path}", file=sys.stderr)


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------


def main() -> None:
    """Run D1 cap-endpoint dominance probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--row",
        action="append",
        type=parse_row,
        help="Row as 'n,u'.  Repeatable.  Default: 89,56.",
    )
    parser.add_argument(
        "--entrance-stride",
        type=int,
        default=1,
        help="Step size when sweeping entrance positions 0..n-1.  Default: 1 (all).",
    )
    parser.add_argument(
        "--progress-every",
        type=int,
        default=20,
        help="Print a progress line every N entrances per row.",
    )
    parser.add_argument(
        "--records-csv",
        type=Path,
        help="Output path for per-competitor records CSV.",
    )
    parser.add_argument(
        "--summary-csv",
        type=Path,
        help="Output path for per-entrance summary CSV.",
    )
    args = parser.parse_args()

    rows = list(args.row or [(89, 56)])

    all_summaries: list[EntranceSummary] = []

    records_handle = None
    writer_records = None
    if args.records_csv is not None:
        records_handle = open(args.records_csv, "w", newline="")  # noqa: SIM115
        writer_records = csv.writer(records_handle)
        writer_records.writerow(RECORD_FIELDS)

    try:
        for row in rows:
            sums = scan_row(
                row,
                entrance_stride=args.entrance_stride,
                progress_every=args.progress_every,
                writer_records=writer_records,
            )
            all_summaries.extend(sums)
    finally:
        if records_handle is not None:
            records_handle.close()
            if args.records_csv is not None:
                print(f"wrote records -> {args.records_csv}", file=sys.stderr)

    if args.summary_csv is not None:
        write_summaries(args.summary_csv, all_summaries)

    # Console summary.
    total_viol = sum(
        s.order_violations + s.center_violations + s.floor_violations + s.nh_violations
        for s in all_summaries
    )
    total_entrances = len(all_summaries)
    total_pass = sum(s.all_pass for s in all_summaries)
    print(
        f"\nFINAL  rows={len(rows)}  entrances={total_entrances}"
        f"  all_pass={total_pass}/{total_entrances}"
        f"  total_violations={total_viol}",
        file=sys.stderr,
    )

    if total_viol > 0:
        print("VIOLATIONS FOUND — D1 NOT TRIVIALLY PROVED", file=sys.stderr)
        sys.exit(1)
    else:
        print("ALL PASS — D1 holds for h_p=0 primary phase", file=sys.stderr)


if __name__ == "__main__":
    main()
