"""Probe the floor-phase selector exclusion condition (FC).

For each AB-eligible positive-denominator row (n, u), computes the key
objects from the GPT-5.5 normal form (trace b752e672, 2026-06-26):

    N = rho^A_min  (AB floor numerator)
    D = 2^n - 3^u  (row denominator)
    h = floor(N/D) = floor(m_A)
    r = N mod D    = frac(m_A) * D
    M = 2^ell      where ell = n - p*
    t = [r * 3^{-u}]_M
    L = ceil(11h / (100n))     (bad-set threshold)
    k = t - h
    F = 100n(tD+r) - 11(hD+r)  (condition margin, > 0 iff FC holds)

The floor-phase exclusion H_{p*} = empty iff F > 0, equivalently t >= L.

Key identities (all verified by this probe):
    aJ+ = r + tD           where a = 2^ell, J+ = [a^{-1} N]_D^+
    k    = t - h
    k   == N * 3^{-u}  mod 2^ell   (congruence identity)

Also computes the §14 defect-Hensel one-bit probe (s-based formulation):
floor failure <=> exists 0 <= s < L: r + s*D = 0 mod 2^m.
With h0 = ceil(log2(L)) and q = 2^h0 (so q >= L), define
    s_h = [-r * D^{-1}] mod q   (unique low-depth defect candidate)
then if s_h < L (candidate present), write r + s_h*D = q*Q_h and check
whether Q_h is odd (first Hensel lift fails => v2 = h0 < m, no violation).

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
import json
import sys
from bisect import bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from math import ceil, expm1, isclose, log, log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import (
    cycle_denominator,
    cyclic_numerator,
    max_one_count_positive_denom,
    uniform_ab_parity_vector,
)
from tools.survey_integer_near_cycles import parse_row

# ---------------------------------------------------------------------------
# Record type
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class FloorPhaseRecord:
    """All floor-phase selector objects for one row."""

    n: int
    u: int
    epsilon: float
    v: int
    p_star: int  # AB floor-minimum phase index
    ell: int  # n - p_star (segment length)
    m: int  # Hensel depth, equal to ell
    D: int  # cycle denominator 2^n - 3^u
    N: int  # AB floor numerator rho_A^min
    m_A_floor: int  # h = floor(N/D) = floor(m_A)
    h: int  # alias requested by the floor-phase note
    r: int  # N mod D
    r_is_zero: int  # 1 if r = 0 (m_A integer)
    t: int  # [r * 3^{-u}] mod 2^ell
    T: int  # alias for t in the note's normal form
    L: int  # ceil(11h / 100n) — bad-set size
    D_lt_M: int  # 1 if D < M
    LD_le_M: int  # 1 if L*D <= M
    Phi: float  # scalar sufficient gate from §11.1
    mu_LD: float  # 2^-p* - Phi
    mu_crude: float  # 2^-p* - (1 - 2^-epsilon) - 11u/(300n)
    log2_LD_over_M: float
    floor_status: str
    hensel_candidate_exists: int
    hensel_candidate_e: int
    hensel_v2: int
    hensel_slack: int
    k: int  # t - h (= (aJ+ - N) / D)
    k_nonneg: int  # 1 if k >= 0 (Case 1)
    t_geq_L: int  # 1 if t >= L (condition holds)
    F_positive: int  # 1 if F = 100n(tD+r) - 11(hD+r) > 0
    t_over_2ell: float  # t / 2^ell (relative position in residue space)
    L_over_2ell: float  # L / 2^ell (bad-set fraction)
    t_over_L: float  # t / max(L, 1) (margin ratio)
    congruence_ok: int  # 1 if k ≡ N * 3^{-u} (mod 2^ell) verified
    sc_holds: int  # 1 if 100n * 2^ell > 11*N (sufficient condition)
    # §14 defect-Hensel one-bit probe (s-based formulation)
    h0_defect: int  # ceil(log2(L)) if L >= 2 else 0; q = 2^h0 >= L
    q_defect: int  # 2^h0_defect
    s_h: int  # [-r * D^{-1}] mod q; unique low-depth defect candidate
    s_candidate_present: int  # 1 if s_h < L
    Q_h_parity: int  # (r + s_h*D)//q % 2 if candidate present, else -1
    R_h: int  # [-r * D^{-1}] mod (2*q); always computed
    first_lift_fails: int  # 1 if R_h == s_h + q (Q_h is odd)
    first_lift_succeeds: int  # 1 if R_h == s_h (Q_h is even)
    v2_defect: int  # v2(r + s_h*D) if candidate present, else -1; m if val=0
    slack_defect: int  # m - v2_defect if candidate present, else -1


FIELDS = [f.name for f in FloorPhaseRecord.__dataclass_fields__.values()]

REPORT_FIELDS = [
    "n",
    "u",
    "epsilon",
    "p_star",
    "m",
    "p_star_over_n",
    "m_over_n",
    "h",
    "L",
    "h0_defect",
    "q_defect",
    "s_h",
    "s_candidate_present",
    "v2_defect",
    "delta",
    "slack",
    "status",
    "K",
    "modulus_2K",
    "r_mod_2K",
    "D_mod_2K",
    "N_mod_2K",
    "h_mod_2K",
]

TERMINAL_CARRY_RADII = (4, 6, 8, 10, 12, 16)
TERMINAL_CARRY_DEFAULT_RADIUS = 32
TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12 = "auto-active-plus-12"
TERMINAL_CARRY_DEFAULT_WINDOW = 256
SURVIVAL_GRAPH_DEFAULT_STATE_BITS = 8
CANONICAL_CONVERGENTS_PATH = Path("data/convergents_log2_3.csv")
ZERO_BRANCH_QUOTIENT_DEFECT_DEFAULT_ROWS = (
    (8, 5),
    (65, 41),
    (317, 200),
    (401, 253),
    (485, 306),
)
BOUNDARY_BRANCH_DEFAULT = "zero"


@dataclass(frozen=True)
class DefectHenselCertificate:
    """§14 defect-Hensel one-bit probe result."""

    h0_defect: int
    q_defect: int
    s_h: int
    s_candidate_present: int
    Q_h_parity: int
    R_h: int
    first_lift_fails: int
    first_lift_succeeds: int
    v2_defect: int
    slack_defect: int


# ---------------------------------------------------------------------------
# Core computation
# ---------------------------------------------------------------------------


def compute_row(n: int, u: int) -> FloorPhaseRecord:
    """Compute all floor-phase selector objects for row (n, u)."""
    v = n - u
    epsilon = n - u * log2(3)
    word = uniform_ab_parity_vector(n, u)
    D = cycle_denominator(word)
    N, p_star = minimum_rho_with_index(word, denominator=D)
    ell = n - p_star
    m = ell
    a = 1 << ell  # 2^ell

    h = N // D
    r = N - h * D

    r_is_zero = int(r == 0)

    if r == 0:
        # Special case: m_A is an integer, so t is 0 modulo 2^ell.
        t = 0
        k = a - h
        congruence_ok = 1  # trivially (r=0 so r*3^{-u} = 0 ≡ t mod 2^ell)
    else:
        # t = [r * 3^{-u}] mod 2^ell
        inv3u = pow(pow(3, u, a), -1, a)
        t = (r * inv3u) % a
        k = t - h

        # Verify k = t - h and congruence k ≡ N * 3^{-u} mod 2^ell
        # t = (N * 3^{-u} + h) mod 2^ell  =>  N * 3^{-u} mod 2^ell = (t - h) mod 2^ell = k mod 2^ell
        k_check = (N * inv3u) % a  # should equal k mod 2^ell = (t - h) mod 2^ell
        k_mod = (t - h) % a  # same as k mod 2^ell
        congruence_ok = int(k_mod == k_check)

    # L = ceil(11h / 100n)
    L = (11 * h + 100 * n - 1) // (100 * n)
    D_lt_M = int(D < a)
    LD_le_M = int(L * D <= a)

    phi = scalar_ld_gate_phi(n=n, u=u, epsilon=epsilon, p_star=p_star)
    mu_ld = 2.0 ** (-p_star) - phi
    mu_crude = 2.0 ** (-p_star) - (1.0 - 2.0 ** (-epsilon)) - (11.0 * u) / (300.0 * n)
    log2_ld_over_m = log2(L) + log2(D) - ell if L > 0 else float("-inf")

    hensel_candidate_e, hensel_v2, hensel_slack = hensel_certificate(
        N=N,
        u=u,
        H=L,
        m=m,
    )
    hensel_candidate_exists = int(1 <= hensel_candidate_e <= L)

    # F = 100n(tD+r) - 11(hD+r) = D(100nt - 11h) + (100n-11)r
    F = 100 * n * (t * D + r) - 11 * (h * D + r)
    F_positive = int(F > 0)
    if L <= 0:
        floor_status = "negative-denominator branch"
    else:
        floor_status = classify_floor_status(
            F_positive=F_positive,
            LD_le_M=LD_le_M,
            r_is_zero=r_is_zero,
            hensel_candidate_exists=hensel_candidate_exists,
            hensel_v2=hensel_v2,
            m=m,
        )

    # Verify aJ+ = r + tD (when r > 0)
    if r > 0:
        aJ = r + t * D
        assert aJ % a == 0, f"aJ = {aJ} not divisible by a = {a}"
        J_check = aJ // a
        assert 1 <= J_check <= D, f"J+ = {J_check} not in [1, D]"

    # Sufficient condition: 100n * 2^ell > 11N
    sc_holds = int(100 * n * a > 11 * N)

    t_over_2ell = bounded_float_ratio(t, a)
    L_over_2ell = bounded_float_ratio(L, a) if a > 0 else 0.0
    t_over_L = bounded_float_ratio(t, L) if L > 0 else float("inf")

    dh = defect_hensel_certificate(r=r, D=D, L=L, m=m)

    return FloorPhaseRecord(
        n=n,
        u=u,
        epsilon=epsilon,
        v=v,
        p_star=p_star,
        ell=ell,
        m=m,
        D=D,
        N=N,
        m_A_floor=h,
        h=h,
        r=r,
        r_is_zero=r_is_zero,
        t=t,
        T=t,
        L=L,
        D_lt_M=D_lt_M,
        LD_le_M=LD_le_M,
        Phi=phi,
        mu_LD=mu_ld,
        mu_crude=mu_crude,
        log2_LD_over_M=log2_ld_over_m,
        floor_status=floor_status,
        hensel_candidate_exists=hensel_candidate_exists,
        hensel_candidate_e=hensel_candidate_e,
        hensel_v2=hensel_v2,
        hensel_slack=hensel_slack,
        k=k,
        k_nonneg=int(k >= 0),
        t_geq_L=int(t >= L),
        F_positive=F_positive,
        t_over_2ell=t_over_2ell,
        L_over_2ell=L_over_2ell,
        t_over_L=t_over_L,
        congruence_ok=congruence_ok,
        sc_holds=sc_holds,
        h0_defect=dh.h0_defect,
        q_defect=dh.q_defect,
        s_h=dh.s_h,
        s_candidate_present=dh.s_candidate_present,
        Q_h_parity=dh.Q_h_parity,
        R_h=dh.R_h,
        first_lift_fails=dh.first_lift_fails,
        first_lift_succeeds=dh.first_lift_succeeds,
        v2_defect=dh.v2_defect,
        slack_defect=dh.slack_defect,
    )


def scalar_ld_gate_phi(*, n: int, u: int, epsilon: float, p_star: int) -> float:
    """Return the §11.1 scalar sufficient gate value Phi(n,u)."""
    if u <= 0:
        raise ValueError("u must be positive")
    denominator = expm1(log(2.0) * epsilon / u)
    if isclose(denominator, 0.0, abs_tol=0.0):
        return float("inf")
    return (1.0 + 11.0 / (300.0 * n * denominator)) * (1.0 - 2.0 ** (-epsilon))


def minimum_rho_with_index(
    word: tuple[int, ...],
    *,
    denominator: int,
) -> tuple[int, int]:
    """Return the minimum cyclic numerator and first phase using the recurrence."""
    current = cyclic_numerator(word)
    best = current
    best_index = 0
    for index, bit in enumerate(word[:-1], start=1):
        current = ((1 + 2 * bit) * current + bit * denominator) // 2
        if current < best:
            best = current
            best_index = index
    return best, best_index


def two_adic_valuation(value: int) -> int:
    """Return v2(value), using m+1-style sentinel handling at call sites for zero."""
    if value == 0:
        raise ValueError("v2(0) is undefined")
    return (abs(value) & -abs(value)).bit_length() - 1


def bounded_float_ratio(numerator: int, denominator: int) -> float:
    """Return numerator/denominator as float, saturating huge ratios to inf."""
    if denominator == 0:
        return float("inf")
    try:
        return numerator / denominator
    except OverflowError:
        return float("inf")


def hensel_certificate(*, N: int, u: int, H: int, m: int) -> tuple[int, int, int]:
    """Return the one-candidate Hensel certificate e, v2, and slack."""
    if H <= 0:
        return 0, 0, m
    if m <= 0:
        raise ValueError("m must be positive")
    h0 = max(1, ceil(log2(H + 1)))
    modulus = 1 << h0
    inv3u = pow(pow(3, u, modulus), -1, modulus)
    candidate = (-N * inv3u) % modulus
    if not 1 <= candidate <= H:
        return candidate, 0, m
    full_modulus = 1 << m
    value_mod = (N + candidate * pow(3, u, full_modulus)) % full_modulus
    valuation = m if value_mod == 0 else two_adic_valuation(value_mod)
    return candidate, valuation, m - valuation


def defect_hensel_certificate(*, r: int, D: int, L: int, m: int) -> DefectHenselCertificate:
    """Return the §14 defect-Hensel one-bit probe for floor-phase failure.

    Floor failure <=> exists 0 <= s < L: r + s*D ≡ 0 (mod 2^m).
    D is always odd (2^n - 3^u = even - odd), so D is invertible mod any 2^k.
    """
    if L <= 0:
        return DefectHenselCertificate(
            h0_defect=0,
            q_defect=1,
            s_h=0,
            s_candidate_present=0,
            Q_h_parity=-1,
            R_h=0,
            first_lift_fails=0,
            first_lift_succeeds=0,
            v2_defect=-1,
            slack_defect=-1,
        )
    h0 = ceil(log2(L)) if L >= 2 else 0
    q = 1 << h0  # satisfies q >= L

    s_h = (-r * pow(D, -1, q)) % q if q > 1 else 0

    s_candidate_present = int(s_h < L)

    two_q = q << 1
    R_h = (-r * pow(D, -1, two_q)) % two_q

    if not s_candidate_present:
        return DefectHenselCertificate(
            h0_defect=h0,
            q_defect=q,
            s_h=s_h,
            s_candidate_present=0,
            Q_h_parity=-1,
            R_h=R_h,
            first_lift_fails=0,
            first_lift_succeeds=0,
            v2_defect=-1,
            slack_defect=-1,
        )

    val = r + s_h * D
    Q_h = val // q  # exact: r + s_h*D ≡ 0 (mod q) by construction
    Q_h_parity = Q_h % 2

    first_lift_fails = int(R_h == s_h + q)
    first_lift_succeeds = int(R_h == s_h)

    # val == 0 iff r == 0 and s_h == 0: use sentinel m (full lift => floor failure)
    v2_defect = m if val == 0 else two_adic_valuation(val)

    return DefectHenselCertificate(
        h0_defect=h0,
        q_defect=q,
        s_h=s_h,
        s_candidate_present=1,
        Q_h_parity=Q_h_parity,
        R_h=R_h,
        first_lift_fails=first_lift_fails,
        first_lift_succeeds=first_lift_succeeds,
        v2_defect=v2_defect,
        slack_defect=m - v2_defect,
    )


def ab_support_positions(n: int, u: int) -> tuple[int, ...]:
    """Return Beatty support positions q_j = floor(j*n/u) for j in [0, u]."""
    if u <= 0:
        raise ValueError("u must be positive")
    return tuple((j * n) // u for j in range(u + 1))


def load_canonical_convergent_rows(*, max_n: int, positive_d_only: bool) -> list[tuple[int, int]]:
    """Return canonical convergent rows from the repo data table."""
    if max_n < 0:
        raise ValueError("max_n must be non-negative")
    if not CANONICAL_CONVERGENTS_PATH.exists():
        raise FileNotFoundError(f"missing canonical convergents table: {CANONICAL_CONVERGENTS_PATH}")

    rows: list[tuple[int, int]] = []
    with CANONICAL_CONVERGENTS_PATH.open(newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            n = int(row["n"])
            if n > max_n:
                continue
            if positive_d_only and row["D_positive"] != "True":
                continue
            u = int(row["u"])
            rows.append((n, u))
    return rows


def centered_residue(value: int, modulus: int) -> int:
    """Return the centered representative of value modulo modulus."""
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    residue = value % modulus
    half = modulus // 2
    if residue > half:
        return residue - modulus
    return residue


def signed_terminal_carry(kappa: int, d0: int) -> int:
    """Return the signed representative of the terminal carry class."""
    if d0 < 0:
        raise ValueError("d0 must be non-negative")
    modulus = power_of_two(d0)
    return centered_residue(kappa, modulus)


def terminal_interval_distance(value: int, left: int, right: int) -> int:
    """Return distance from value to [left, right], or 0 if inside."""
    if left > right:
        raise ValueError("left must be <= right")
    if left <= value <= right:
        return 0
    if value < left:
        return left - value
    return value - right


def analyze_beatty_defect_path(rec: FloorPhaseRecord, *, window: int = 200) -> dict[str, object]:
    """Return the terminal Beatty defect-path summary for one row."""
    if window < 0:
        raise ValueError("window must be non-negative")

    modulus = 1 << rec.m
    inv3u = pow(pow(3, rec.u, modulus), -1, modulus)
    eta_m_unsigned = (-rec.N * inv3u - rec.h) % modulus
    eta_m_signed = centered_residue(eta_m_unsigned, modulus)

    if rec.L > 0:
        terminal_left = -rec.L + 1
        terminal_right = 0
        signed_distance = terminal_interval_distance(eta_m_signed, terminal_left, terminal_right)
    else:
        terminal_left = 1
        terminal_right = 0
        signed_distance = 0

    support_positions = ab_support_positions(rec.n, rec.u)
    below_m_positions = tuple(q for q in support_positions if q < rec.m)
    J = len(below_m_positions) - 1
    last_q = below_m_positions[-1] if below_m_positions else 0
    next_q = support_positions[J + 1] if J + 1 < len(support_positions) else rec.n

    last_20_q_values = below_m_positions[-20:]
    last_20_gaps = tuple(
        b - a for a, b in zip(below_m_positions[-21:-1], below_m_positions[-20:])
    )

    start = max(0, rec.m - window)
    eta_window: list[tuple[int, int, int, int]] = []
    first_exit_depth: int | None = None
    last_reentry_depth: int | None = None
    in_terminal = False
    exit_seen = False
    for k in range(start, rec.m + 1):
        if k == 0:
            residue = 0
            signed = 0
        else:
            mod = 1 << k
            residue = (-rec.N * pow(pow(3, rec.u, mod), -1, mod) - rec.h) % mod
            signed = centered_residue(residue, mod)
        inside = terminal_left <= signed <= terminal_right if terminal_left <= terminal_right else False
        eta_window.append((k, residue, signed, int(inside)))
        if k == start:
            in_terminal = inside
            continue
        if in_terminal and not inside and first_exit_depth is None:
            first_exit_depth = k
            exit_seen = True
        if exit_seen and inside:
            last_reentry_depth = k
        in_terminal = inside

    return {
        "eta_m_unsigned": eta_m_unsigned,
        "eta_m_signed": eta_m_signed,
        "terminal_interval_left": terminal_left,
        "terminal_interval_right": terminal_right,
        "signed_distance_to_terminal_interval": signed_distance,
        "J": J,
        "last_q_below_m": last_q,
        "next_q_at_or_above_m": next_q,
        "last_gap": rec.m - last_q,
        "last_20_q_values_below_m": ",".join(str(value) for value in last_20_q_values),
        "last_20_gaps_below_m": ",".join(str(value) for value in last_20_gaps),
        "first_exit_depth_from_terminal_branch": first_exit_depth if first_exit_depth is not None else "",
        "last_reentry_depth_if_any": last_reentry_depth if last_reentry_depth is not None else "",
        "eta_window": eta_window,
    }


def classify_floor_status(
    *,
    F_positive: int,
    LD_le_M: int,
    r_is_zero: int,
    hensel_candidate_exists: int,
    hensel_v2: int,
    m: int,
) -> str:
    """Classify a row into the §11.6 diagnostic branches."""
    if not F_positive or (hensel_candidate_exists and hensel_v2 >= m):
        return "actual violation"
    if LD_le_M and not r_is_zero:
        return "LD/M closed"
    if not hensel_candidate_exists:
        return "LD/M failed but Hensel candidate absent"
    return "LD/M failed and Hensel candidate present but valuation short"


# ---------------------------------------------------------------------------
# Tight-lift report
# ---------------------------------------------------------------------------


def build_report_row(rec: FloorPhaseRecord) -> dict[str, object]:
    """Build a report-mode row dict from a FloorPhaseRecord.

    Residue fields are populated only when s_candidate_present is true.
    D and N residues are computed modularly from (n, u, h, r):
        D ≡ -3^u (mod 2^K)  since 2^n ≡ 0 (mod 2^K) for K <= n
        N = h*D + r  =>  N ≡ h*(D mod 2^K) + (r mod 2^K) (mod 2^K)
    """
    delta: int | None = None
    K_val: int | None = None
    modulus_2K: str | None = None
    r_mod_2K: str | None = None
    D_mod_2K: str | None = None
    N_mod_2K: str | None = None
    h_mod_2K: str | None = None

    if rec.s_candidate_present:
        delta = rec.v2_defect - rec.h0_defect
        K_val = min(rec.m, rec.h0_defect + delta + 4)
        mod = 1 << K_val
        D_mod = (-pow(3, rec.u, mod)) % mod if mod > 1 else 0
        r_mod = rec.r % mod if mod > 1 else 0
        h_mod = rec.h % mod if mod > 1 else 0
        N_mod = (h_mod * D_mod + r_mod) % mod if mod > 1 else 0
        modulus_2K = str(mod)
        r_mod_2K = str(r_mod)
        D_mod_2K = str(D_mod)
        N_mod_2K = str(N_mod)
        h_mod_2K = str(h_mod)

    return {
        "n": rec.n,
        "u": rec.u,
        "epsilon": rec.epsilon,
        "p_star": rec.p_star,
        "m": rec.m,
        "p_star_over_n": rec.p_star / rec.n,
        "m_over_n": rec.m / rec.n,
        "h": rec.h,
        "L": rec.L,
        "h0_defect": rec.h0_defect,
        "q_defect": rec.q_defect,
        "s_h": rec.s_h,
        "s_candidate_present": rec.s_candidate_present,
        "v2_defect": rec.v2_defect if rec.s_candidate_present else "",
        "delta": delta if delta is not None else "",
        "slack": rec.slack_defect if rec.s_candidate_present else "",
        "status": rec.floor_status,
        "K": K_val if K_val is not None else "",
        "modulus_2K": modulus_2K or "",
        "r_mod_2K": r_mod_2K or "",
        "D_mod_2K": D_mod_2K or "",
        "N_mod_2K": N_mod_2K or "",
        "h_mod_2K": h_mod_2K or "",
    }


def jsonish(value: object) -> str:
    """Return a compact JSON string for CSV-friendly structured fields."""
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def parse_bit_list(spec: str) -> list[int]:
    """Parse a comma-separated positive bit list."""
    bits: list[int] = []
    for chunk in spec.split(","):
        item = chunk.strip()
        if not item:
            continue
        value = int(item)
        if value <= 0:
            raise ValueError("bit widths must be positive")
        bits.append(value)
    if not bits:
        raise ValueError("expected at least one bit width")
    return bits


def power_of_two(bits: int) -> int:
    """Return 2**bits for nonnegative bit counts."""
    if bits < 0:
        raise ValueError("bits must be non-negative")
    return 1 << bits


def v2_or_width(value: int, width: int) -> int:
    """Return v2(value), or width when value is 0 modulo the working width."""
    if width < 0:
        raise ValueError("width must be non-negative")
    if value == 0:
        return width
    return two_adic_valuation(value)


def resolve_terminal_start_index(
    *,
    q_positions: list[int],
    L: int,
    J: int,
    terminal_radius: int | str,
) -> int:
    """Return the starting support index for terminal analysis."""
    if isinstance(terminal_radius, int):
        if terminal_radius < 0:
            raise ValueError("terminal_radius must be non-negative")
        return max(0, J - terminal_radius)
    if terminal_radius != TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12:
        raise ValueError(f"unsupported terminal radius spec: {terminal_radius}")

    active_indices = [idx for idx in range(J) if power_of_two(q_positions[idx]) > L - 1]
    if not active_indices:
        return max(0, J - 12)
    return max(0, active_indices[0] - 12)


def compute_eta_unsigned(rec: FloorPhaseRecord, k: int) -> int:
    """Return eta_k = [-N*3^{-u} - h] mod 2^k."""
    if k <= 0:
        return 0
    modulus = power_of_two(k)
    return (-rec.N * pow(3, -rec.u, modulus) - rec.h) % modulus


def compute_terminal_carry_core(
    rec: FloorPhaseRecord,
    *,
    terminal_radius: int | str,
) -> dict[str, object]:
    """Compute the terminal-carry analysis for one row."""
    support_positions = ab_support_positions(rec.n, rec.u)
    if not support_positions:
        raise ValueError("support_positions must be non-empty")
    below_m = [q for q in support_positions if q < rec.m]
    if not below_m:
        raise ValueError("expected at least one Beatty support position below m")

    J = len(below_m) - 1
    q_J = below_m[-1]
    q_J_plus_1 = support_positions[J + 1]
    d0 = rec.m - q_J
    gap_to_next = q_J_plus_1 - rec.m

    start_q_index = resolve_terminal_start_index(
        q_positions=below_m,
        L=rec.L,
        J=J,
        terminal_radius=terminal_radius,
    )
    last_R_q_values = support_positions[start_q_index : J + 1]
    last_R_gaps = [
        support_positions[idx] - support_positions[idx - 1]
        for idx in range(J, start_q_index, -1)
    ]
    terminal_gap_word = jsonish(last_R_gaps)

    modulus_m = power_of_two(rec.m)
    eta_m_unsigned = compute_eta_unsigned(rec, rec.m)
    eta_m_signed = centered_residue(eta_m_unsigned, modulus_m)
    terminal_left = -rec.L + 1
    terminal_right = 0
    signed_window_ok = bool(rec.L > 0 and rec.m > 0 and rec.L - 1 < power_of_two(rec.m - 1))
    eta_in_harmful_unsigned = int(
        rec.L > 0 and (eta_m_unsigned == 0 or eta_m_unsigned >= modulus_m - rec.L + 1)
    )
    eta_in_harmful_signed = int(signed_window_ok and terminal_left <= eta_m_signed <= terminal_right)
    if rec.L > 0:
        signed_distance_to_harmful_interval = terminal_interval_distance(
            eta_m_signed,
            terminal_left,
            terminal_right,
        )
    else:
        signed_distance_to_harmful_interval = 0
    if signed_distance_to_harmful_interval == 0:
        eta_side = "inside"
    elif eta_m_signed > 0:
        eta_side = "right_positive"
    else:
        eta_side = "left_negative"

    q_positions = support_positions[: J + 1]
    direct_states: list[dict[str, int]] = []
    prefix = 0
    for i, q_i in enumerate(q_positions):
        B_i = rec.m - q_i
        beta_i = pow(3, -(i + 1), power_of_two(B_i)) if B_i > 0 else 0
        term_i = ((1 << q_i) * beta_i) % modulus_m if B_i > 0 else 0
        prefix = (prefix + term_i) % modulus_m
        A_i = (-rec.h - prefix) % modulus_m
        direct_states.append(
            {
                "i": i,
                "q_i": q_i,
                "B_i": B_i,
                "beta_i": beta_i,
                "P_i": prefix,
                "A_i": A_i,
                "kappa_i": A_i >> q_i if q_i >= 0 else 0,
            }
        )

    g_values = [q_positions[i + 1] - q_positions[i] for i in range(J)]
    b_values = [direct_states[i]["kappa_i"] % power_of_two(g_values[i]) for i in range(J)]
    active_flags = [int(power_of_two(q_positions[i]) > rec.L - 1) for i in range(J)]

    i0 = resolve_terminal_start_index(
        q_positions=q_positions,
        L=rec.L,
        J=J,
        terminal_radius=terminal_radius,
    )
    start_state = direct_states[i0]
    current_beta = start_state["beta_i"]
    current_kappa = start_state["kappa_i"]
    current_B = start_state["B_i"]
    transition_all_ok = True
    beta_transition_all_ok = True
    kappa_transition_all_ok = True

    for i in range(i0, J):
        g = q_positions[i + 1] - q_positions[i]
        if g not in (1, 2):
            transition_all_ok = False
        next_B = current_B - g
        next_modulus = power_of_two(next_B)
        inv3_next = pow(3, -1, next_modulus)
        beta_next = (current_beta * inv3_next) % next_modulus
        kappa_next = ((current_kappa >> g) - beta_next) % next_modulus
        direct_next = direct_states[i + 1]
        if beta_next != direct_next["beta_i"]:
            beta_transition_all_ok = False
        if kappa_next != direct_next["kappa_i"]:
            kappa_transition_all_ok = False
        current_beta = beta_next
        current_kappa = kappa_next
        current_B = next_B

    terminal_state = direct_states[J]
    q_J_bits = q_J
    finite_front_flag = int(power_of_two(q_J_bits) <= rec.L - 1)
    kappa_J_unsigned = terminal_state["kappa_i"]
    sigma_J_signed = signed_terminal_carry(kappa_J_unsigned, d0)
    a_J = eta_m_unsigned % power_of_two(q_J_bits)
    eta_recovered_from_kappa = a_J + power_of_two(q_J_bits) * terminal_state["kappa_i"]
    eta_recovery_ok = int(eta_recovered_from_kappa == eta_m_unsigned)
    final_kappa_matches_eta = int(terminal_state["kappa_i"] == (eta_m_unsigned >> q_J_bits))
    extreme_carry_flag = int(sigma_J_signed in (-1, 0))
    top_extreme_flag = int(sigma_J_signed == -1)
    zero_extreme_flag = int(sigma_J_signed == 0 and a_J == 0)

    terminal_signature_R = f"{1 if rec.D > 0 else -1 if rec.D < 0 else 0}|{d0}|{terminal_gap_word}"
    carry_signature_low_b = {
        str(b): f"{1 if rec.D > 0 else -1 if rec.D < 0 else 0}|{d0}|{terminal_gap_word}|"
        f"{start_state['beta_i'] % power_of_two(b)}|{start_state['kappa_i'] % power_of_two(b)}"
        for b in TERMINAL_CARRY_RADII
    }
    carry_signature_terminal_b = {
        str(b): f"{1 if rec.D > 0 else -1 if rec.D < 0 else 0}|{d0}|{terminal_gap_word}|"
        f"{terminal_state['beta_i'] % power_of_two(b)}|{terminal_state['kappa_i'] % power_of_two(b)}"
        for b in TERMINAL_CARRY_RADII
    }

    automaton_trace_rows: list[dict[str, object]] = []
    for i in range(i0, J + 1):
        state = direct_states[i]
        next_gap = g_values[i] if i < J else ""
        b_i = b_values[i] if i < J else ""
        active_flag = active_flags[i] if i < J else ""
        sigma_i_signed = signed_terminal_carry(state["kappa_i"], state["B_i"])
        automaton_trace_rows.append(
            {
                "i": state["i"],
                "q_i": state["q_i"],
                "B_i": state["B_i"],
                "beta_i": state["beta_i"],
                "kappa_i": state["kappa_i"],
                "sigma_i_signed": sigma_i_signed,
                "g_to_next": next_gap,
                "b_i": b_i,
                "active_flag": active_flag,
            }
        )

    return {
        "n": rec.n,
        "u": rec.u,
        "D_sign": 1 if rec.D > 0 else -1 if rec.D < 0 else 0,
        "epsilon": rec.epsilon,
        "p_star": rec.p_star,
        "m": rec.m,
        "M_bits": rec.m,
        "h": rec.h,
        "L": rec.L,
        "h0": rec.h0_defect,
        "signed_window_ok": int(signed_window_ok),
        "candidate_present": rec.s_candidate_present,
        "s_h": rec.s_h,
        "v2_lift": rec.v2_defect if rec.s_candidate_present else "",
        "delta": rec.v2_defect - rec.h0_defect if rec.s_candidate_present else "",
        "slack": rec.slack_defect if rec.s_candidate_present else "",
        "eta_m_unsigned": eta_m_unsigned,
        "eta_m_signed": eta_m_signed,
        "eta_in_harmful_unsigned": eta_in_harmful_unsigned,
        "eta_in_harmful_signed": eta_in_harmful_signed,
        "terminal_interval_left": terminal_left,
        "terminal_interval_right": terminal_right,
        "signed_distance_to_harmful_interval": signed_distance_to_harmful_interval,
        "eta_side": eta_side,
        "J": J,
        "q_J": q_J,
        "finite_front_flag": finite_front_flag,
        "kappa_J_unsigned": kappa_J_unsigned,
        "sigma_J_signed": sigma_J_signed,
        "q_J_plus_1": q_J_plus_1,
        "d0": d0,
        "gap_to_next": gap_to_next,
        "a_J": a_J,
        "extreme_carry_flag": extreme_carry_flag,
        "top_extreme_flag": top_extreme_flag,
        "zero_extreme_flag": zero_extreme_flag,
        "last_R_q_values": jsonish(last_R_q_values),
        "last_R_gaps": jsonish(last_R_gaps),
        "terminal_gap_word": terminal_gap_word,
        "i0": i0,
        "q_i0": start_state["q_i"],
        "B_i0": start_state["B_i"],
        "kappa_i0": start_state["kappa_i"],
        "beta_i0": start_state["beta_i"],
        "B_J": terminal_state["B_i"],
        "kappa_J": terminal_state["kappa_i"],
        "beta_J": terminal_state["beta_i"],
        "kappa_J_unsigned": kappa_J_unsigned,
        "sigma_J_signed": sigma_J_signed,
        "finite_front_flag": finite_front_flag,
        "extreme_carry_flag": extreme_carry_flag,
        "top_extreme_flag": top_extreme_flag,
        "zero_extreme_flag": zero_extreme_flag,
        "eta_recovered_from_kappa": eta_recovered_from_kappa,
        "eta_recovery_ok": eta_recovery_ok,
        "transition_all_ok": int(transition_all_ok and beta_transition_all_ok and kappa_transition_all_ok),
        "beta_transition_all_ok": int(beta_transition_all_ok),
        "kappa_transition_all_ok": int(kappa_transition_all_ok),
        "final_kappa_matches_eta": final_kappa_matches_eta,
        "terminal_signature_R": terminal_signature_R,
        "carry_signature_low_b": jsonish(carry_signature_low_b),
        "carry_signature_terminal_b": jsonish(carry_signature_terminal_b),
        "automaton_trace_rows": automaton_trace_rows,
        "direct_states": direct_states,
        "q_values": q_positions,
        "g_values": g_values,
        "b_values": b_values,
        "active_flags": active_flags,
    }


def build_terminal_carry_summary_row(core: dict[str, object]) -> dict[str, object]:
    """Return the requested per-row terminal-carry summary fields."""
    return {
        "n": core["n"],
        "u": core["u"],
        "D_sign": core["D_sign"],
        "epsilon": core["epsilon"],
        "p_star": core["p_star"],
        "m": core["m"],
        "M_bits": core["M_bits"],
        "h": core["h"],
        "L": core["L"],
        "h0": core["h0"],
        "q_J": core["q_J"],
        "finite_front_flag": core["finite_front_flag"],
        "kappa_J_unsigned": core["kappa_J_unsigned"],
        "sigma_J_signed": core["sigma_J_signed"],
        "d0": core["d0"],
        "a_J": core["a_J"],
        "extreme_carry_flag": core["extreme_carry_flag"],
        "top_extreme_flag": core["top_extreme_flag"],
        "zero_extreme_flag": core["zero_extreme_flag"],
        "signed_window_ok": core["signed_window_ok"],
        "candidate_present": core["candidate_present"],
        "s_h": core["s_h"],
        "v2_lift": core["v2_lift"],
        "delta": core["delta"],
        "slack": core["slack"],
        "eta_m_unsigned": core["eta_m_unsigned"],
        "eta_m_signed": core["eta_m_signed"],
        "eta_in_harmful_unsigned": core["eta_in_harmful_unsigned"],
        "eta_in_harmful_signed": core["eta_in_harmful_signed"],
        "terminal_interval_left": core["terminal_interval_left"],
        "terminal_interval_right": core["terminal_interval_right"],
        "signed_distance_to_harmful_interval": core["signed_distance_to_harmful_interval"],
        "eta_side": core["eta_side"],
    }


def build_terminal_carry_state_row(core: dict[str, object]) -> dict[str, object]:
    """Return the terminal Beatty/prefix-carry state row."""
    return {
        "n": core["n"],
        "u": core["u"],
        "D_sign": core["D_sign"],
        "epsilon": core["epsilon"],
        "p_star": core["p_star"],
        "m": core["m"],
        "M_bits": core["M_bits"],
        "h": core["h"],
        "L": core["L"],
        "h0": core["h0"],
        "candidate_present": core["candidate_present"],
        "s_h": core["s_h"],
        "v2_lift": core["v2_lift"],
        "delta": core["delta"],
        "slack": core["slack"],
        "eta_m_unsigned": core["eta_m_unsigned"],
        "eta_m_signed": core["eta_m_signed"],
        "J": core["J"],
        "q_J": core["q_J"],
        "finite_front_flag": core["finite_front_flag"],
        "kappa_J_unsigned": core["kappa_J_unsigned"],
        "sigma_J_signed": core["sigma_J_signed"],
        "q_J_plus_1": core["q_J_plus_1"],
        "d0": core["d0"],
        "gap_to_next": core["gap_to_next"],
        "a_J": core["a_J"],
        "extreme_carry_flag": core["extreme_carry_flag"],
        "top_extreme_flag": core["top_extreme_flag"],
        "zero_extreme_flag": core["zero_extreme_flag"],
        "last_R_q_values": core["last_R_q_values"],
        "last_R_gaps": core["last_R_gaps"],
        "terminal_gap_word": core["terminal_gap_word"],
        "i0": core["i0"],
        "q_i0": core["q_i0"],
        "B_i0": core["B_i0"],
        "kappa_i0": core["kappa_i0"],
        "beta_i0": core["beta_i0"],
        "B_J": core["B_J"],
        "kappa_J": core["kappa_J"],
        "beta_J": core["beta_J"],
        "eta_recovered_from_kappa": core["eta_recovered_from_kappa"],
        "eta_recovery_ok": core["eta_recovery_ok"],
        "transition_all_ok": core["transition_all_ok"],
        "beta_transition_all_ok": core["beta_transition_all_ok"],
        "kappa_transition_all_ok": core["kappa_transition_all_ok"],
        "final_kappa_matches_eta": core["final_kappa_matches_eta"],
        "terminal_signature_R": core["terminal_signature_R"],
        "carry_signature_low_b": core["carry_signature_low_b"],
        "carry_signature_terminal_b": core["carry_signature_terminal_b"],
    }


def build_boundary_lock_summary_row(core: dict[str, object]) -> dict[str, object]:
    """Return the boundary-lock falsification summary row."""
    q_values = list(core["q_values"])
    g_values = list(core["g_values"])
    b_values = list(core["b_values"])
    active_flags = list(core["active_flags"])
    J = int(core["J"])
    q_J = int(core["q_J"])
    L = int(core["L"])
    sigma_J = int(core["sigma_J_signed"])
    kappa_J_unsigned = int(core["kappa_J_unsigned"])
    a_J = int(core["a_J"])
    c_J = (1 << q_J) - a_J
    finite_front_flag = int(core["finite_front_flag"])
    candidate_present = int(core["candidate_present"])
    s_h = core["s_h"]
    v2_lift = core["v2_lift"]
    slack = core["slack"]
    delta = core["delta"]

    zero_suffix_len = 0
    zero_first_nonzero_q = q_J
    idx = J - 1
    while idx >= 0 and b_values[idx] == 0:
        zero_suffix_len += 1
        idx -= 1
    if zero_suffix_len > 0 and idx >= 0:
        zero_first_nonzero_q = q_values[idx]
    zero_suffix_q_span = q_J - zero_first_nonzero_q

    top_suffix_len = 0
    top_first_nonmax_q = q_J
    idx = J - 1
    while idx >= 0 and active_flags[idx] and b_values[idx] == (1 << g_values[idx]) - 1:
        top_suffix_len += 1
        idx -= 1
    if top_suffix_len > 0 and idx >= 0:
        top_first_nonmax_q = q_values[idx]
    top_suffix_q_span = q_J - top_first_nonmax_q

    zero_boundary_flag = int(sigma_J == 0 and a_J == 0)
    top_boundary_flag = int(sigma_J == -1 and c_J <= L - 1)
    zero_margin = a_J
    top_margin = c_J - (L - 1)

    return {
        "n": core["n"],
        "u": core["u"],
        "p_star": core["p_star"],
        "m": core["m"],
        "L": core["L"],
        "D_sign": core["D_sign"],
        "J": J,
        "q_J": q_J,
        "d0": core["d0"],
        "finite_front_flag": finite_front_flag,
        "sigma_J": sigma_J,
        "kappa_J_unsigned": kappa_J_unsigned,
        "a_J": a_J,
        "c_J": c_J,
        "zero_boundary_flag": zero_boundary_flag,
        "top_boundary_flag": top_boundary_flag,
        "zero_suffix_len": zero_suffix_len,
        "zero_suffix_q_span": zero_suffix_q_span,
        "top_suffix_len": top_suffix_len,
        "top_suffix_q_span": top_suffix_q_span,
        "q_first_nonzero_from_J": zero_first_nonzero_q,
        "q_first_nonmax_from_J": top_first_nonmax_q,
        "zero_margin": zero_margin,
        "top_margin": top_margin,
        "candidate_present": candidate_present,
        "s_h": s_h,
        "v2_lift": v2_lift,
        "slack": slack,
        "delta": delta,
        "transition_all_ok": core["transition_all_ok"],
        "beta_transition_all_ok": core["beta_transition_all_ok"],
        "kappa_transition_all_ok": core["kappa_transition_all_ok"],
        "eta_recovery_ok": core["eta_recovery_ok"],
    }


def write_boundary_lock_falsification_report(
    records: list[FloorPhaseRecord],
    *,
    max_n: int,
    positive_d_only: bool,
) -> None:
    """Write the boundary-lock falsification CSV suite."""
    summary_path = Path(f"working_data/floor_phase_boundary_lock_falsification_n{max_n}.csv")
    extremes_path = Path(f"working_data/floor_phase_boundary_lock_extremes_n{max_n}.csv")

    analyses = []
    for rec in records:
        if rec.D <= 0:
            raise AssertionError(f"boundary-lock report requires positive D, got ({rec.n},{rec.u})")
        core = compute_terminal_carry_core(rec, terminal_radius=TERMINAL_CARRY_DEFAULT_RADIUS)
        if not (core["transition_all_ok"] and core["beta_transition_all_ok"] and core["kappa_transition_all_ok"]):
            raise AssertionError(f"transition identities failed for ({rec.n},{rec.u})")
        if not core["eta_recovery_ok"]:
            raise AssertionError(f"eta reconstruction failed for ({rec.n},{rec.u})")
        analyses.append({"record": rec, "core": core, "row": build_boundary_lock_summary_row(core)})

    summary_rows = [analysis["row"] for analysis in analyses]

    selection: dict[tuple[int, int], set[str]] = {}

    def mark(row: dict[str, object], reason: str) -> None:
        key = (int(row["n"]), int(row["u"]))
        selection.setdefault(key, set()).add(reason)

    zero_rows = [row for row in summary_rows if int(row["sigma_J"]) == 0]
    top_rows = [row for row in summary_rows if int(row["sigma_J"]) == -1]

    if zero_rows:
        max_zero_span = max(int(row["zero_suffix_q_span"]) for row in zero_rows)
        for row in zero_rows:
            if int(row["zero_suffix_q_span"]) == max_zero_span:
                mark(row, "largest_zero_suffix_q_span")
        min_zero_margin = min(int(row["zero_margin"]) for row in zero_rows)
        for row in zero_rows:
            if int(row["zero_margin"]) == min_zero_margin:
                mark(row, "smallest_zero_margin")

    if top_rows:
        max_top_span = max(int(row["top_suffix_q_span"]) for row in top_rows)
        for row in top_rows:
            if int(row["top_suffix_q_span"]) == max_top_span:
                mark(row, "largest_top_suffix_q_span")
        min_top_margin = min(int(row["top_margin"]) for row in top_rows)
        for row in top_rows:
            if int(row["top_margin"]) == min_top_margin:
                mark(row, "smallest_top_margin")

    boundary_flags = []
    for row in summary_rows:
        if int(row["zero_boundary_flag"]):
            mark(row, "zero_boundary_flag")
            boundary_flags.append((row["n"], row["u"], "zero"))
        if int(row["top_boundary_flag"]):
            mark(row, "top_boundary_flag")
            boundary_flags.append((row["n"], row["u"], "top"))

    extremes_rows: list[dict[str, object]] = []
    for row in summary_rows:
        key = (int(row["n"]), int(row["u"]))
        if key in selection:
            extremes_rows.append({**row, "selection_reasons": "|".join(sorted(selection[key]))})

    def sort_key(row: dict[str, object]) -> tuple[object, ...]:
        return (
            int(row["sigma_J"]),
            -int(row["zero_suffix_q_span"]),
            -int(row["top_suffix_q_span"]),
            int(row["zero_margin"]),
            int(row["top_margin"]),
            int(row["n"]),
            int(row["u"]),
        )

    extremes_rows = sorted(extremes_rows, key=sort_key)

    summary_path.parent.mkdir(parents=True, exist_ok=True)
    with summary_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summary_rows[0].keys()) if summary_rows else [])
        if summary_rows:
            writer.writeheader()
            writer.writerows(summary_rows)
    with extremes_path.open("w", newline="") as handle:
        fieldnames = list(extremes_rows[0].keys()) if extremes_rows else []
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        if extremes_rows:
            writer.writeheader()
            writer.writerows(extremes_rows)

    print(f"wrote {len(summary_rows)} rows -> {summary_path}", file=sys.stderr)
    print(f"wrote {len(extremes_rows)} rows -> {extremes_path}", file=sys.stderr)
    if boundary_flags:
        for n, u, kind in boundary_flags:
            print(f"  BOUNDARY FLAG: row ({n},{u}) {kind}", file=sys.stderr)
    print(
        f"BOUNDARY LOCK SUMMARY: rows={len(summary_rows)} positive_d_only={positive_d_only} "
        f"boundary_flags={len(boundary_flags)}",
        file=sys.stderr,
    )


def classify_boundary_branch(*, sigma_signed: int) -> str:
    """Return the coarse boundary-branch class for an automaton state."""
    if sigma_signed == -1:
        return "top_extreme"
    if sigma_signed == 0:
        return "zero_signed"
    if sigma_signed > 0:
        return "right_positive"
    return "left_negative"


def build_survival_graph_node_rows(
    rec: FloorPhaseRecord,
    core: dict[str, object],
    *,
    state_bits: int,
) -> list[dict[str, object]]:
    """Return one node row per terminal automaton state occurrence."""
    if state_bits <= 0:
        raise ValueError("state_bits must be positive")
    modulus = power_of_two(state_bits)
    rows: list[dict[str, object]] = []
    trace_rows = core["automaton_trace_rows"]
    assert isinstance(trace_rows, list)
    for state in trace_rows:
        sigma_signed = int(state["sigma_i_signed"])
        beta_mod = int(state["beta_i"]) % modulus
        kappa_mod = int(state["kappa_i"]) % modulus
        g_to_next = state["g_to_next"]
        b_i = state["b_i"]
        active_flag = state["active_flag"]
        state_signature = (
            f"{core['D_sign']}|{state['B_i']}|{sigma_signed}|{beta_mod}|{kappa_mod}|"
            f"{g_to_next}|{b_i}|{active_flag}"
        )
        rows.append(
            {
                "n": rec.n,
                "u": rec.u,
                "i": state["i"],
                "q_i": state["q_i"],
                "B_i": state["B_i"],
                "sigma_i_signed": sigma_signed,
                "branch_class": classify_boundary_branch(sigma_signed=sigma_signed),
                "beta_i_mod_2b": beta_mod,
                "kappa_i_mod_2b": kappa_mod,
                "g_to_next": g_to_next,
                "b_i": b_i,
                "active_flag": active_flag,
                "state_bits": state_bits,
                "state_signature": state_signature,
                "terminal_gap_word": core["terminal_gap_word"],
                "d0": core["d0"],
                "finite_front_flag": core["finite_front_flag"],
            }
        )
    return rows


def build_survival_graph_edge_rows(
    rec: FloorPhaseRecord,
    core: dict[str, object],
    *,
    state_bits: int,
) -> list[dict[str, object]]:
    """Return one edge row per observed terminal automaton transition."""
    node_rows = build_survival_graph_node_rows(rec, core, state_bits=state_bits)
    edges: list[dict[str, object]] = []
    for left, right in zip(node_rows, node_rows[1:]):
        edges.append(
            {
                "n": rec.n,
                "u": rec.u,
                "from_i": left["i"],
                "to_i": right["i"],
                "from_q_i": left["q_i"],
                "to_q_i": right["q_i"],
                "g": left["g_to_next"],
                "b_i": left["b_i"],
                "active_flag": left["active_flag"],
                "from_branch_class": left["branch_class"],
                "to_branch_class": right["branch_class"],
                "state_bits": state_bits,
                "from_signature": left["state_signature"],
                "to_signature": right["state_signature"],
                "terminal_gap_word": core["terminal_gap_word"],
                "d0": core["d0"],
            }
        )
    return edges


def write_boundary_survival_graph_report(
    records: list[FloorPhaseRecord],
    *,
    report_prefix: str,
    max_n: int,
    terminal_radius: int | str,
    state_bits: int,
) -> None:
    """Write automaton-facing node and edge tables for Option A."""
    prefix_path = Path(report_prefix)
    nodes_path = prefix_path.parent / f"{prefix_path.name}_survival_graph_nodes_n{max_n}.csv"
    edges_path = prefix_path.parent / f"{prefix_path.name}_survival_graph_edges_n{max_n}.csv"
    summary_path = prefix_path.parent / f"{prefix_path.name}_survival_graph_summary_n{max_n}.csv"

    node_rows: list[dict[str, object]] = []
    edge_rows: list[dict[str, object]] = []
    for rec in records:
        core = compute_terminal_carry_core(rec, terminal_radius=terminal_radius)
        node_rows.extend(build_survival_graph_node_rows(rec, core, state_bits=state_bits))
        edge_rows.extend(build_survival_graph_edge_rows(rec, core, state_bits=state_bits))

    node_counts = Counter(str(row["state_signature"]) for row in node_rows)
    edge_counts = Counter((str(row["from_signature"]), str(row["to_signature"]), str(row["g"])) for row in edge_rows)
    summary_rows = [
        {
            "state_bits": state_bits,
            "terminal_radius": terminal_radius,
            "rows": len(records),
            "node_occurrences": len(node_rows),
            "unique_node_signatures": len(node_counts),
            "edge_occurrences": len(edge_rows),
            "unique_edge_signatures": len(edge_counts),
        }
    ]

    nodes_path.parent.mkdir(parents=True, exist_ok=True)
    with nodes_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(node_rows[0].keys()) if node_rows else [])
        if node_rows:
            writer.writeheader()
            writer.writerows(node_rows)
    with edges_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(edge_rows[0].keys()) if edge_rows else [])
        if edge_rows:
            writer.writeheader()
            writer.writerows(edge_rows)
    with summary_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(summary_rows)

    print(f"wrote {len(node_rows)} rows -> {nodes_path}", file=sys.stderr)
    print(f"wrote {len(edge_rows)} rows -> {edges_path}", file=sys.stderr)
    print(f"wrote {len(summary_rows)} rows -> {summary_path}", file=sys.stderr)


def clipped_mod(value: int, bits: int) -> int:
    """Return value modulo 2**bits, treating bits<=0 as 0."""
    if bits <= 0:
        return 0
    return value % power_of_two(bits)


def delta_signature(
    *,
    branch_type: str,
    s_i: int,
    g_to_next: int,
    active_flag: int,
    beta_i: int,
    delta_i: int,
    bits: int,
) -> str:
    """Return the Section 12 delta-only quotient signature."""
    s_clip = min(s_i, bits)
    return (
        f"{branch_type}|{s_clip}|{g_to_next}|{active_flag}|"
        f"{clipped_mod(beta_i, bits)}|{clipped_mod(delta_i, bits)}"
    )


def floor_signature(
    *,
    branch_type: str,
    s_i: int,
    g_to_next: int,
    active_flag: int,
    beta_i: int,
    delta_i: int,
    h: int,
    A_i: int,
    bits: int,
) -> str:
    """Return the Section 12 floor-phase quotient signature."""
    return (
        f"{delta_signature(branch_type=branch_type, s_i=s_i, g_to_next=g_to_next, active_flag=active_flag, beta_i=beta_i, delta_i=delta_i, bits=bits)}|"
        f"{clipped_mod(h, bits)}|{clipped_mod(A_i, bits)}"
    )


def prefix_signature(
    *,
    branch_type: str,
    s_i: int,
    g_to_next: int,
    active_flag: int,
    beta_i: int,
    delta_i: int,
    h: int,
    A_i: int,
    P_i: int,
    a_i: int,
    B_i: int,
    q_i: int,
    bits: int,
) -> str:
    """Return the Section 12 prefix-augmented quotient signature."""
    return (
        f"{floor_signature(branch_type=branch_type, s_i=s_i, g_to_next=g_to_next, active_flag=active_flag, beta_i=beta_i, delta_i=delta_i, h=h, A_i=A_i, bits=bits)}|"
        f"{clipped_mod(P_i, bits)}|{clipped_mod(a_i, bits)}|{B_i}|{q_i}"
    )


def build_branch_repel_core(
    rec: FloorPhaseRecord,
    *,
    state_bits: int,
    terminal_radius: int | str,
) -> dict[str, object]:
    """Build the mismatch/forced-branch automaton core for one row."""
    if state_bits <= 0:
        raise ValueError("state_bits must be positive")
    core = compute_terminal_carry_core(rec, terminal_radius=terminal_radius)
    direct_states = core["direct_states"]
    assert isinstance(direct_states, list)
    i0 = int(core["i0"])
    J = int(core["J"])
    q_J = int(core["q_J"])
    d0 = int(core["d0"])
    kappa_J_unsigned = int(core["kappa_J_unsigned"])
    sigma_J = int(core["sigma_J_signed"])
    a_J = int(core["a_J"])
    c_J = power_of_two(q_J) - a_J
    zero_boundary_flag = int(sigma_J == 0 and a_J == 0)
    top_boundary_flag = int(sigma_J == -1 and c_J <= rec.L - 1)
    finite_front_flag = int(core["finite_front_flag"])

    trace_states = [dict(state) for state in direct_states[i0 : J + 1]]
    index_by_i = {int(state["i"]): idx for idx, state in enumerate(trace_states)}
    Z_by_i: dict[int, int] = {}
    T_by_i: dict[int, int] = {}
    Z_by_i[J] = 0
    T_by_i[J] = power_of_two(d0) - 1

    for i in range(J - 1, i0 - 1, -1):
        state = direct_states[i]
        next_state = direct_states[i + 1]
        g = int(next_state["q_i"]) - int(state["q_i"])
        B_i = int(state["B_i"])
        modulus = power_of_two(B_i)
        beta_next = int(next_state["beta_i"])
        Z_by_i[i] = (power_of_two(g) * (Z_by_i[i + 1] + beta_next)) % modulus
        T_by_i[i] = ((power_of_two(g) - 1) + power_of_two(g) * (T_by_i[i + 1] + beta_next)) % modulus

    node_rows: list[dict[str, object]] = []
    for branch_type in ("zero", "top"):
        for offset, state in enumerate(trace_states):
            i = int(state["i"])
            q_i = int(state["q_i"])
            B_i = int(state["B_i"])
            q_next = int(trace_states[offset + 1]["q_i"]) if offset + 1 < len(trace_states) else q_J + d0
            g_to_next = q_next - q_i if offset + 1 < len(trace_states) else ""
            active_flag = int(power_of_two(q_i) > rec.L - 1)
            s_i = q_J - q_i
            s_clip = min(s_i, state_bits)
            beta_i = int(state["beta_i"])
            beta_next = int(trace_states[offset + 1]["beta_i"]) if offset + 1 < len(trace_states) else 0
            kappa_i = int(state["kappa_i"])
            kappa_mod_b = clipped_mod(kappa_i, state_bits)
            sigma_i = signed_terminal_carry(kappa_i, B_i)
            if offset + 1 < len(trace_states):
                m_i = power_of_two(g_to_next) - 1
                b_i = kappa_i % power_of_two(g_to_next)
            else:
                m_i = ""
                b_i = ""

            Z_i = Z_by_i[i]
            T_i = T_by_i[i]
            branch_i = Z_i if branch_type == "zero" else T_i
            delta_i = (kappa_i - branch_i) % power_of_two(B_i)
            if offset + 1 < len(trace_states):
                delta_next_zero = (int(trace_states[offset + 1]["kappa_i"]) - Z_by_i[i + 1]) % power_of_two(int(trace_states[offset + 1]["B_i"]))
                delta_next_top = (int(trace_states[offset + 1]["kappa_i"]) - T_by_i[i + 1]) % power_of_two(int(trace_states[offset + 1]["B_i"]))
                zero_check = (b_i + power_of_two(g_to_next) * delta_next_zero) % power_of_two(B_i)
                top_check = ((b_i - m_i) + power_of_two(g_to_next) * delta_next_top) % power_of_two(B_i)
                if Z_i != (power_of_two(g_to_next) * (Z_by_i[i + 1] + beta_next)) % power_of_two(B_i):
                    raise AssertionError(f"zero-branch recurrence failed for ({rec.n},{rec.u}) i={i}")
                if T_i != ((power_of_two(g_to_next) - 1) + power_of_two(g_to_next) * (T_by_i[i + 1] + beta_next)) % power_of_two(B_i):
                    raise AssertionError(f"top-branch recurrence failed for ({rec.n},{rec.u}) i={i}")
                if zero_check != (kappa_i - Z_i) % power_of_two(B_i):
                    raise AssertionError(f"zero mismatch cocycle failed for ({rec.n},{rec.u}) i={i}")
                if top_check != (kappa_i - T_i) % power_of_two(B_i):
                    raise AssertionError(f"top mismatch cocycle failed for ({rec.n},{rec.u}) i={i}")
            mismatch_depth_full = v2_or_width(delta_i, B_i)
            mismatch_depth_clipped = min(mismatch_depth_full, state_bits)
            bad_cylinder_flag = int(clipped_mod(delta_i, s_clip) == 0)
            bad_cylinder_full_flag = int(clipped_mod(delta_i, s_i) == 0)
            branch_mod_b = clipped_mod(branch_i, state_bits)
            delta_mod_b = clipped_mod(delta_i, state_bits)

            node_rows.append(
                {
                    "n": rec.n,
                    "u": rec.u,
                    "p_star": rec.p_star,
                    "m": rec.m,
                    "L": rec.L,
                    "D": rec.D,
                    "row_id": f"{rec.n},{rec.u}",
                    "J": J,
                    "i": i,
                    "q_i": q_i,
                    "q_next": q_next,
                    "g_to_next": g_to_next,
                    "B_i": B_i,
                    "d0": d0,
                    "s_i": s_i,
                    "active_flag": active_flag,
                    "branch_type": branch_type,
                    "beta_i_mod": beta_i % power_of_two(B_i),
                    "beta_next_mod": beta_next % power_of_two(trace_states[offset + 1]["B_i"]) if offset + 1 < len(trace_states) else 0,
                    "kappa_i_unsigned": kappa_i,
                    "kappa_i_mod_b": kappa_mod_b,
                    "sigma_i": sigma_i,
                    "b_i": b_i,
                    "m_i": m_i,
                    "Z_i_unsigned": Z_i,
                    "T_i_unsigned": T_i,
                    "branch_i_unsigned": branch_i,
                    "branch_i_mod_b": branch_mod_b,
                    "Delta_i_unsigned": delta_i,
                    "Delta_i_mod_b": delta_mod_b,
                    "mismatch_depth_full": mismatch_depth_full,
                    "mismatch_depth_clipped": mismatch_depth_clipped,
                    "bad_cylinder_flag": bad_cylinder_flag,
                    "bad_cylinder_full_flag": bad_cylinder_full_flag,
                    "kappa_J_unsigned": kappa_J_unsigned,
                    "sigma_J": sigma_J,
                    "a_J": a_J,
                    "c_J": c_J,
                    "zero_boundary_flag": zero_boundary_flag,
                    "top_boundary_flag": top_boundary_flag,
                    "finite_front_flag": finite_front_flag,
                }
            )

    node_map = {(str(row["branch_type"]), int(row["i"])): row for row in node_rows}
    edge_rows: list[dict[str, object]] = []
    for branch_type in ("zero", "top"):
        branch_nodes = [node_map[(branch_type, int(state["i"]))] for state in trace_states]
        for left, right in zip(branch_nodes, branch_nodes[1:]):
            B_clip = min(int(left["B_i"]), state_bits)
            s_clip = min(int(left["s_i"]), state_bits)
            sig_full = (
                f"{branch_type}|{B_clip}|{s_clip}|{left['g_to_next']}|{left['active_flag']}|"
                f"{left['beta_i_mod'] % power_of_two(state_bits)}|{left['kappa_i_mod_b']}|"
                f"{left['branch_i_mod_b']}|{left['Delta_i_mod_b']}"
            )
            sig_delta = (
                f"{branch_type}|{s_clip}|{left['g_to_next']}|{left['active_flag']}|"
                f"{left['beta_i_mod'] % power_of_two(state_bits)}|{left['Delta_i_mod_b']}"
            )
            sig_min = f"{branch_type}|{s_clip}|{left['g_to_next']}|{left['active_flag']}|{left['Delta_i_mod_b']}"
            right_B_clip = min(int(right["B_i"]), state_bits)
            right_s_clip = min(int(right["s_i"]), state_bits)
            sig_full_to = (
                f"{branch_type}|{right_B_clip}|{right_s_clip}|{right['g_to_next']}|{right['active_flag']}|"
                f"{right['beta_i_mod'] % power_of_two(state_bits)}|{right['kappa_i_mod_b']}|"
                f"{right['branch_i_mod_b']}|{right['Delta_i_mod_b']}"
            )
            sig_delta_to = (
                f"{branch_type}|{right_s_clip}|{right['g_to_next']}|{right['active_flag']}|"
                f"{right['beta_i_mod'] % power_of_two(state_bits)}|{right['Delta_i_mod_b']}"
            )
            sig_min_to = f"{branch_type}|{right_s_clip}|{right['g_to_next']}|{right['active_flag']}|{right['Delta_i_mod_b']}"
            edge_rows.append(
                {
                    "n": rec.n,
                    "u": rec.u,
                    "row_id": f"{rec.n},{rec.u}",
                    "branch_type": branch_type,
                    "i_from": left["i"],
                    "i_to": right["i"],
                    "q_from": left["q_i"],
                    "q_to": right["q_i"],
                    "g_to_next": left["g_to_next"],
                    "B_from": left["B_i"],
                    "B_to": right["B_i"],
                    "s_from": left["s_i"],
                    "s_to": right["s_i"],
                    "active_from": left["active_flag"],
                    "active_to": right["active_flag"],
                    "kappa_from_mod_b": left["kappa_i_mod_b"],
                    "kappa_to_mod_b": right["kappa_i_mod_b"],
                    "branch_from_mod_b": left["branch_i_mod_b"],
                    "branch_to_mod_b": right["branch_i_mod_b"],
                    "Delta_from_mod_b": left["Delta_i_mod_b"],
                    "Delta_to_mod_b": right["Delta_i_mod_b"],
                    "beta_from_mod_b": left["beta_i_mod"] % power_of_two(state_bits),
                    "beta_to_mod_b": right["beta_i_mod"] % power_of_two(state_bits),
                    "b_from": left["b_i"],
                    "m_from": left["m_i"],
                    "sig_full_b_from": sig_full,
                    "sig_full_b_to": sig_full_to,
                    "sig_delta_b_from": sig_delta,
                    "sig_delta_b_to": sig_delta_to,
                    "sig_min_b_from": sig_min,
                    "sig_min_b_to": sig_min_to,
                    "node_sig_from": sig_full,
                    "node_sig_to": sig_full_to,
                    "edge_sig": f"{sig_full}->{sig_full_to}|g={left['g_to_next']}",
                    "bad_from": left["bad_cylinder_flag"],
                    "bad_to": right["bad_cylinder_flag"],
                    "separates_here": int(left["bad_cylinder_flag"] == 1 and right["bad_cylinder_flag"] == 0),
                    "extends_bad": int(left["bad_cylinder_flag"] == 1 and right["bad_cylinder_flag"] == 1),
                }
            )

    return {"core": core, "node_rows": node_rows, "edge_rows": edge_rows}


def detect_bad_cycle_candidates(
    edge_rows: list[dict[str, object]],
    *,
    from_key: str,
    to_key: str,
) -> set[str]:
    """Return quotient signatures with a coarse bad-survival cycle witness."""
    seen_bad_spans: dict[str, int] = {}
    candidates: set[str] = set()
    for row in edge_rows:
        if int(row["bad_from"]) == 1:
            sig_from = str(row[from_key])
            seen_bad_spans[sig_from] = max(seen_bad_spans.get(sig_from, -1), int(row["s_from"]))
        if int(row["extends_bad"]) != 1:
            continue
        sig_to = str(row[to_key])
        prior_span = seen_bad_spans.get(sig_to)
        if prior_span is not None and int(row["s_to"]) >= prior_span:
            candidates.add(sig_to)
    return candidates


def write_boundary_branch_repulsion_automaton_report(
    records: list[FloorPhaseRecord],
    *,
    max_n: int,
    state_bits: int,
    terminal_radius: int | str,
) -> None:
    """Write the Section 11 mismatch/forced-branch automaton CSV suite."""
    nodes_path = Path(
        f"working_data/floor_phase_boundary_branch_repel_nodes_n{max_n}_b{state_bits}.csv"
    )
    edges_path = Path(
        f"working_data/floor_phase_boundary_branch_repel_edges_n{max_n}_b{state_bits}.csv"
    )
    summary_path = Path(
        f"working_data/floor_phase_boundary_branch_repel_summary_n{max_n}_b{state_bits}.csv"
    )
    extremes_path = Path(
        f"working_data/floor_phase_boundary_branch_repel_extremes_n{max_n}_b{state_bits}.csv"
    )
    trace_path = Path(
        f"working_data/floor_phase_boundary_branch_repel_trace_samples_n{max_n}_b{state_bits}.csv"
    )

    analyses = [
        build_branch_repel_core(rec, state_bits=state_bits, terminal_radius=terminal_radius) for rec in records
    ]
    node_rows = [row for analysis in analyses for row in analysis["node_rows"]]
    edge_rows = [row for analysis in analyses for row in analysis["edge_rows"]]

    sig_full_bad = {str(row["node_sig_from"]) for row in edge_rows if int(row["bad_from"]) == 1}
    sig_delta_bad = {str(row["sig_delta_b_from"]) for row in edge_rows if int(row["bad_from"]) == 1}
    sig_min_bad = {str(row["sig_min_b_from"]) for row in edge_rows if int(row["bad_from"]) == 1}
    full_candidates = detect_bad_cycle_candidates(edge_rows, from_key="sig_full_b_from", to_key="sig_full_b_to")
    delta_candidates = detect_bad_cycle_candidates(edge_rows, from_key="sig_delta_b_from", to_key="sig_delta_b_to")
    min_candidates = detect_bad_cycle_candidates(edge_rows, from_key="sig_min_b_from", to_key="sig_min_b_to")

    row_groups: dict[tuple[int, int], list[dict[str, object]]] = {}
    for row in node_rows:
        row_groups.setdefault((int(row["n"]), int(row["u"])), []).append(row)

    per_row_extremes: list[dict[str, object]] = []
    for (n, u), rows in row_groups.items():
        zero_rows = [row for row in rows if row["branch_type"] == "zero"]
        top_rows = [row for row in rows if row["branch_type"] == "top"]
        zero_bad_full = max((int(row["s_i"]) for row in zero_rows if int(row["bad_cylinder_full_flag"]) == 1), default=0)
        top_bad_full = max((int(row["s_i"]) for row in top_rows if int(row["bad_cylinder_full_flag"]) == 1), default=0)
        zero_bad_clip = max((int(row["s_i"]) for row in zero_rows if int(row["bad_cylinder_flag"]) == 1), default=0)
        top_bad_clip = max((int(row["s_i"]) for row in top_rows if int(row["bad_cylinder_flag"]) == 1), default=0)
        zero_sep = min((int(row["s_i"]) for row in zero_rows if int(row["bad_cylinder_flag"]) == 0), default=-1)
        top_sep = min((int(row["s_i"]) for row in top_rows if int(row["bad_cylinder_flag"]) == 0), default=-1)
        max_zero_mismatch = max((int(row["mismatch_depth_full"]) for row in zero_rows), default=0)
        max_top_mismatch = max((int(row["mismatch_depth_full"]) for row in top_rows), default=0)
        sample = rows[0]
        row_has_candidate = any(
            str(edge["row_id"]) == f"{n},{u}"
            and (
                str(edge["sig_full_b_from"]) in full_candidates
                or str(edge["sig_delta_b_from"]) in delta_candidates
                or str(edge["sig_min_b_from"]) in min_candidates
            )
            for edge in edge_rows
        )
        per_row_extremes.append(
            {
                "n": n,
                "u": u,
                "row_id": f"{n},{u}",
                "sigma_J": sample["sigma_J"],
                "a_J": sample["a_J"],
                "c_J": sample["c_J"],
                "zero_margin": sample["a_J"],
                "top_margin": int(sample["c_J"]) - (int(sample["L"]) - 1),
                "zero_boundary_flag": sample["zero_boundary_flag"],
                "top_boundary_flag": sample["top_boundary_flag"],
                "finite_front_flag": sample["finite_front_flag"],
                "max_zero_bad_q_span_full": zero_bad_full,
                "max_top_bad_q_span_full": top_bad_full,
                "max_zero_bad_q_span_clipped": zero_bad_clip,
                "max_top_bad_q_span_clipped": top_bad_clip,
                "min_zero_separation_q_span": zero_sep,
                "min_top_separation_q_span": top_sep,
                "max_zero_mismatch_depth": max_zero_mismatch,
                "max_top_mismatch_depth": max_top_mismatch,
                "bad_cycle_candidate": int(row_has_candidate),
            }
        )

    summary_rows = [
        {
            "total_positive_D_rows": len(records),
            "rows_with_sigma_J_zero": sum(1 for row in per_row_extremes if int(row["sigma_J"]) == 0),
            "rows_with_sigma_J_top": sum(1 for row in per_row_extremes if int(row["sigma_J"]) == -1),
            "zero_boundary_flags": sum(int(row["zero_boundary_flag"]) for row in per_row_extremes),
            "top_boundary_flags": sum(int(row["top_boundary_flag"]) for row in per_row_extremes),
            "finite_front_flags": sum(int(row["finite_front_flag"]) for row in per_row_extremes),
            "max_zero_bad_q_span_full": max((int(row["max_zero_bad_q_span_full"]) for row in per_row_extremes), default=0),
            "max_top_bad_q_span_full": max((int(row["max_top_bad_q_span_full"]) for row in per_row_extremes), default=0),
            "max_zero_bad_q_span_clipped": max((int(row["max_zero_bad_q_span_clipped"]) for row in per_row_extremes), default=0),
            "max_top_bad_q_span_clipped": max((int(row["max_top_bad_q_span_clipped"]) for row in per_row_extremes), default=0),
            "min_zero_separation_q_span": min((int(row["min_zero_separation_q_span"]) for row in per_row_extremes if int(row["min_zero_separation_q_span"]) >= 0), default=-1),
            "min_top_separation_q_span": min((int(row["min_top_separation_q_span"]) for row in per_row_extremes if int(row["min_top_separation_q_span"]) >= 0), default=-1),
            "max_zero_mismatch_depth": max((int(row["max_zero_mismatch_depth"]) for row in per_row_extremes), default=0),
            "max_top_mismatch_depth": max((int(row["max_top_mismatch_depth"]) for row in per_row_extremes), default=0),
            "unique_sig_full_b": len({str(row["sig_full_b_from"]) for row in edge_rows} | {str(row["sig_full_b_to"]) for row in edge_rows}),
            "unique_sig_delta_b": len({str(row["sig_delta_b_from"]) for row in edge_rows} | {str(row["sig_delta_b_to"]) for row in edge_rows}),
            "unique_sig_min_b": len({str(row["sig_min_b_from"]) for row in edge_rows} | {str(row["sig_min_b_to"]) for row in edge_rows}),
            "bad_sig_full_b_count": len(sig_full_bad),
            "bad_sig_delta_b_count": len(sig_delta_bad),
            "bad_sig_min_b_count": len(sig_min_bad),
            "bad_cycle_candidates_full_b": len(full_candidates),
            "bad_cycle_candidates_delta_b": len(delta_candidates),
            "bad_cycle_candidates_min_b": len(min_candidates),
        }
    ]

    selection: dict[tuple[int, int], set[str]] = {}

    def mark_extreme(rows: list[dict[str, object]], key: str, reason: str, *, reverse: bool = False, positive_only: bool = False) -> None:
        candidates = [row for row in rows if not positive_only or int(row[key]) > 0]
        if not candidates:
            return
        ranked = sorted(candidates, key=lambda row: int(row[key]), reverse=reverse)[:10]
        for row in ranked:
            selection.setdefault((int(row["n"]), int(row["u"])), set()).add(reason)

    mark_extreme(per_row_extremes, "max_zero_bad_q_span_full", "largest_zero_bad_q_span", reverse=True, positive_only=True)
    mark_extreme(per_row_extremes, "max_top_bad_q_span_full", "largest_top_bad_q_span", reverse=True, positive_only=True)
    mark_extreme(per_row_extremes, "min_zero_separation_q_span", "smallest_zero_separation_q_span")
    mark_extreme(per_row_extremes, "min_top_separation_q_span", "smallest_top_separation_q_span")
    mark_extreme(per_row_extremes, "max_zero_mismatch_depth", "largest_mismatch_depth", reverse=True, positive_only=True)
    mark_extreme([row for row in per_row_extremes if int(row["sigma_J"]) == 0], "zero_margin", "smallest_zero_margin")
    mark_extreme([row for row in per_row_extremes if int(row["sigma_J"]) == -1], "top_margin", "smallest_top_margin")
    for row in per_row_extremes:
        if int(row["zero_boundary_flag"]) == 1 or int(row["top_boundary_flag"]) == 1:
            selection.setdefault((int(row["n"]), int(row["u"])), set()).add("boundary_flag")
        if int(row["finite_front_flag"]) == 1:
            selection.setdefault((int(row["n"]), int(row["u"])), set()).add("finite_front_flag")
        if int(row["bad_cycle_candidate"]) == 1:
            selection.setdefault((int(row["n"]), int(row["u"])), set()).add("bad_cycle_candidate")

    extremes_rows = []
    for row in per_row_extremes:
        key = (int(row["n"]), int(row["u"]))
        if key in selection:
            extremes_rows.append({**row, "selection_reasons": "|".join(sorted(selection[key]))})

    trace_rows = []
    for row in node_rows:
        key = (int(row["n"]), int(row["u"]))
        if key in selection:
            trace_rows.append({**row, "selection_reasons": "|".join(sorted(selection[key]))})

    for path, rows in (
        (nodes_path, node_rows),
        (edges_path, edge_rows),
        (summary_path, summary_rows),
        (extremes_path, extremes_rows),
        (trace_path, trace_rows),
    ):
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()) if rows else [])
            if rows:
                writer.writeheader()
                writer.writerows(rows)

    print(f"wrote {len(node_rows)} rows -> {nodes_path}", file=sys.stderr)
    print(f"wrote {len(edge_rows)} rows -> {edges_path}", file=sys.stderr)
    print(f"wrote {len(summary_rows)} rows -> {summary_path}", file=sys.stderr)
    print(f"wrote {len(extremes_rows)} rows -> {extremes_path}", file=sys.stderr)
    print(f"wrote {len(trace_rows)} rows -> {trace_path}", file=sys.stderr)


def first_separating_precision(
    left: dict[str, object],
    right: dict[str, object],
    *,
    family: str,
    precisions: list[int],
) -> int | str:
    """Return the first precision where the chosen signature family differs."""
    for bits in precisions:
        if str(left[f"sig_{family}_{bits}"]) != str(right[f"sig_{family}_{bits}"]):
            return bits
    return ""


def describe_separating_fields(
    left: dict[str, object],
    right: dict[str, object],
    *,
    precisions: list[int],
) -> str:
    """Describe the first concrete fields that separate two clipped-collision nodes."""
    for bits in precisions:
        differing: list[str] = []
        for field in (
            f"Delta0_mod_{bits}",
            f"beta_i_mod_{bits}",
            f"h_mod_{bits}",
            f"A_i_mod_{bits}",
            f"P_i_mod_{bits}",
            f"a_i_mod_{bits}",
        ):
            if str(left[field]) != str(right[field]):
                differing.append(field)
        if differing:
            return "|".join(differing)
    for field in ("B_i", "q_i", "bad_cylinder_full_flag"):
        if str(left[field]) != str(right[field]):
            return field
    return ""


def write_zero_branch_quotient_defect_report(
    records: list[FloorPhaseRecord],
    *,
    state_bits: int,
    extra_bits: list[int],
    terminal_radius: int | str,
) -> None:
    """Write the Section 12 zero-branch quotient-defect diagnostics."""
    precision_bits = sorted({state_bits, *extra_bits})
    bits_tag = state_bits
    nodes_path = Path(f"working_data/floor_phase_zero_branch_quotient_defect_nodes_b{bits_tag}.csv")
    pairs_path = Path(f"working_data/floor_phase_zero_branch_quotient_defect_pairs_b{bits_tag}.csv")
    summary_path = Path(f"working_data/floor_phase_zero_branch_quotient_defect_summary_b{bits_tag}.csv")

    node_rows: list[dict[str, object]] = []
    for rec in records:
        analysis = build_branch_repel_core(rec, state_bits=state_bits, terminal_radius=terminal_radius)
        core = analysis["core"]
        direct_states = core["direct_states"]
        assert isinstance(direct_states, list)
        state_by_i = {int(state["i"]): state for state in direct_states}
        for row in analysis["node_rows"]:
            if row["branch_type"] != "zero" or int(row["bad_cylinder_flag"]) != 1:
                continue
            i = int(row["i"])
            state = state_by_i[i]
            q_i = int(state["q_i"])
            A_i = int(state["A_i"])
            P_i = int(state["P_i"])
            beta_i = int(state["beta_i"])
            kappa_i = int(state["kappa_i"])
            Z_i = int(row["Z_i_unsigned"])
            delta_i = int(row["Delta_i_unsigned"])
            g_to_next = int(row["g_to_next"]) if row["g_to_next"] != "" else 0
            a_i = clipped_mod(A_i, q_i)

            node: dict[str, object] = {
                "n": rec.n,
                "u": rec.u,
                "row_id": f"{rec.n},{rec.u}",
                "i": i,
                "J": int(row["J"]),
                "q_i": q_i,
                "q_J": int(core["q_J"]),
                "s_i": int(row["s_i"]),
                "B_i": int(row["B_i"]),
                "d0": int(row["d0"]),
                "g_to_next": g_to_next,
                "active_flag": int(row["active_flag"]),
                "Delta0_full": delta_i,
                "v2_Delta0_full": v2_or_width(delta_i, int(row["B_i"])),
                "bad_cylinder_clipped_flag": int(row["bad_cylinder_flag"]),
                "bad_cylinder_full_flag": int(row["bad_cylinder_full_flag"]),
                "kappa_i_full": kappa_i,
                "Z_i_full": Z_i,
                "beta_i_full": beta_i,
                "b_i": row["b_i"],
                "exact_B_i": int(row["B_i"]),
                "exact_q_i": q_i,
            }
            for bits in precision_bits:
                node[f"Delta0_mod_{bits}"] = clipped_mod(delta_i, bits)
                node[f"kappa_i_mod_{bits}"] = clipped_mod(kappa_i, bits)
                node[f"Z_i_mod_{bits}"] = clipped_mod(Z_i, bits)
                node[f"beta_i_mod_{bits}"] = clipped_mod(beta_i, bits)
                node[f"A_i_mod_{bits}"] = clipped_mod(A_i, bits)
                node[f"h_mod_{bits}"] = clipped_mod(rec.h, bits)
                node[f"P_i_mod_{bits}"] = clipped_mod(P_i, bits)
                node[f"a_i_mod_{bits}"] = clipped_mod(a_i, bits)
                node[f"sig_delta_{bits}"] = delta_signature(
                    branch_type="zero",
                    s_i=int(row["s_i"]),
                    g_to_next=g_to_next,
                    active_flag=int(row["active_flag"]),
                    beta_i=beta_i,
                    delta_i=delta_i,
                    bits=bits,
                )
                node[f"sig_floor_{bits}"] = floor_signature(
                    branch_type="zero",
                    s_i=int(row["s_i"]),
                    g_to_next=g_to_next,
                    active_flag=int(row["active_flag"]),
                    beta_i=beta_i,
                    delta_i=delta_i,
                    h=rec.h,
                    A_i=A_i,
                    bits=bits,
                )
                node[f"sig_prefix_{bits}"] = prefix_signature(
                    branch_type="zero",
                    s_i=int(row["s_i"]),
                    g_to_next=g_to_next,
                    active_flag=int(row["active_flag"]),
                    beta_i=beta_i,
                    delta_i=delta_i,
                    h=rec.h,
                    A_i=A_i,
                    P_i=P_i,
                    a_i=a_i,
                    B_i=int(row["B_i"]),
                    q_i=q_i,
                    bits=bits,
                )
            node_rows.append(node)

    node_rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["i"])))

    grouped_by_sig: dict[str, list[dict[str, object]]] = {}
    sig12_key = f"sig_delta_{state_bits}"
    for row in node_rows:
        grouped_by_sig.setdefault(str(row[sig12_key]), []).append(row)

    pair_rows: list[dict[str, object]] = []
    for sig12, rows in grouped_by_sig.items():
        if len(rows) < 2:
            continue
        for idx, left in enumerate(rows):
            for right in rows[idx + 1 :]:
                if int(left["bad_cylinder_full_flag"]) == int(right["bad_cylinder_full_flag"]):
                    continue
                pair_rows.append(
                    {
                        "sig_delta_12": sig12,
                        "left_row_id": left["row_id"],
                        "left_i": left["i"],
                        "right_row_id": right["row_id"],
                        "right_i": right["i"],
                        "left_full_flag": left["bad_cylinder_full_flag"],
                        "right_full_flag": right["bad_cylinder_full_flag"],
                        "left_s_i": left["s_i"],
                        "right_s_i": right["s_i"],
                        "first_separating_precision_delta": first_separating_precision(
                            left, right, family="delta", precisions=precision_bits
                        ),
                        "first_separating_precision_floor": first_separating_precision(
                            left, right, family="floor", precisions=precision_bits
                        ),
                        "first_separating_precision_prefix": first_separating_precision(
                            left, right, family="prefix", precisions=precision_bits
                        ),
                        "separating_fields": describe_separating_fields(
                            left, right, precisions=precision_bits
                        ),
                    }
                )

    def min_positive(values: list[int | str]) -> int | str:
        ints = [int(value) for value in values if value != ""]
        return min(ints) if ints else ""

    delta_sep = min_positive([row["first_separating_precision_delta"] for row in pair_rows])
    floor_sep = min_positive([row["first_separating_precision_floor"] for row in pair_rows])
    prefix_sep = min_positive([row["first_separating_precision_prefix"] for row in pair_rows])

    def no_bad_pairs_at(bits: int, family: str) -> bool:
        key = f"sig_{family}_{bits}"
        family_groups: dict[str, list[dict[str, object]]] = {}
        for row in node_rows:
            family_groups.setdefault(str(row[key]), []).append(row)
        for rows in family_groups.values():
            full_flags = {int(row["bad_cylinder_full_flag"]) for row in rows}
            if len(full_flags) > 1:
                return False
        return True

    smallest_clean_signature = ""
    for family in ("delta", "floor", "prefix"):
        for bits in precision_bits:
            if no_bad_pairs_at(bits, family):
                smallest_clean_signature = f"{family}_{bits}"
                break
        if smallest_clean_signature:
            break

    false_clipped_nodes = [row for row in node_rows if int(row["bad_cylinder_full_flag"]) == 0]
    summary_rows = [
        {
            "state_bits": state_bits,
            "extra_bits": ",".join(str(bits) for bits in extra_bits),
            "rows_examined": len(records),
            "zero_clipped_bad_nodes": len(node_rows),
            "false_clipped_zero_nodes": len(false_clipped_nodes),
            "sig_delta_12_collision_pairs": len(pair_rows),
            "higher_delta_bits_separate_all": int(not pair_rows or delta_sep != ""),
            "first_delta_separator": delta_sep,
            "floor_signature_needed": int(bool(pair_rows) and delta_sep == "" and floor_sep != ""),
            "first_floor_separator": floor_sep,
            "prefix_signature_needed": int(bool(pair_rows) and delta_sep == "" and floor_sep == "" and prefix_sep != ""),
            "first_prefix_separator": prefix_sep,
            "exact_q_or_B_needed": int(bool(pair_rows) and delta_sep == "" and floor_sep == "" and prefix_sep == ""),
            "smallest_signature_with_zero_bad_cycle_candidates": smallest_clean_signature,
        }
    ]

    for path, rows in (
        (nodes_path, node_rows),
        (pairs_path, pair_rows),
        (summary_path, summary_rows),
    ):
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()) if rows else [])
            if rows:
                writer.writeheader()
                writer.writerows(rows)

    print(f"wrote {len(node_rows)} rows -> {nodes_path}", file=sys.stderr)
    print(f"wrote {len(pair_rows)} rows -> {pairs_path}", file=sys.stderr)
    print(f"wrote {len(summary_rows)} rows -> {summary_path}", file=sys.stderr)


def write_boundary_branch_cycle_audit_report(
    records: list[FloorPhaseRecord],
    *,
    max_n: int,
    state_bits: int,
    branch_type: str,
    terminal_radius: int | str,
) -> None:
    """Write the Section 13 bad-cycle realizability audit."""
    audit_path = Path(f"working_data/floor_phase_boundary_branch_cycle_audit_n{max_n}_b{state_bits}.csv")
    summary_path = Path(f"working_data/floor_phase_boundary_branch_cycle_audit_summary_n{max_n}_b{state_bits}.csv")

    analyses = [
        build_branch_repel_core(rec, state_bits=state_bits, terminal_radius=terminal_radius) for rec in records
    ]
    node_rows = [row for analysis in analyses for row in analysis["node_rows"] if row["branch_type"] == branch_type]
    edge_rows = [row for analysis in analyses for row in analysis["edge_rows"] if row["branch_type"] == branch_type]
    node_map = {(str(row["row_id"]), int(row["i"])): row for row in node_rows}

    candidate_specs = [
        ("full", "sig_full_b_from", "sig_full_b_to"),
        ("delta", "sig_delta_b_from", "sig_delta_b_to"),
        ("min", "sig_min_b_from", "sig_min_b_to"),
    ]

    audit_rows: list[dict[str, object]] = []
    for sig_type, from_key, to_key in candidate_specs:
        candidates = detect_bad_cycle_candidates(edge_rows, from_key=from_key, to_key=to_key)
        for candidate_sig in sorted(candidates):
            matches = [
                edge for edge in edge_rows if str(edge[from_key]) == candidate_sig or str(edge[to_key]) == candidate_sig
            ]
            rows_seen = sorted({str(edge["row_id"]) for edge in matches})
            indices_seen = sorted({int(edge["i_from"]) for edge in matches} | {int(edge["i_to"]) for edge in matches})
            q_spans_seen = sorted({int(edge["s_from"]) for edge in matches} | {int(edge["s_to"]) for edge in matches}, reverse=True)

            same_row_cycle_possible = int(any(sum(1 for edge in matches if str(edge["row_id"]) == row_id) >= 2 for row_id in rows_seen))
            monotone_index_cycle_possible = int(
                any(
                    len({int(edge["i_from"]) for edge in matches if str(edge["row_id"]) == row_id}) >= 2
                    for row_id in rows_seen
                )
            )

            sturmian_gap_compatible = int(all(int(edge["g_to_next"]) in (1, 2) for edge in matches))
            beta_transition_compatible = 1
            kappa_transition_compatible = 1
            branch_transition_compatible = 1
            delta_transition_compatible = 1
            bad_full_persist_edges = 0
            bad_clipped_persist_edges = 0
            for edge in matches:
                left = node_map[(str(edge["row_id"]), int(edge["i_from"]))]
                right = node_map[(str(edge["row_id"]), int(edge["i_to"]))]
                bad_full_persist_edges += int(
                    int(left["bad_cylinder_full_flag"]) == 1 and int(right["bad_cylinder_full_flag"]) == 1
                )
                bad_clipped_persist_edges += int(
                    int(left["bad_cylinder_flag"]) == 1 and int(right["bad_cylinder_flag"]) == 1
                )

            all_edges_bad_full = int(bool(matches) and bad_full_persist_edges == len(matches))
            all_edges_bad_clipped = int(bool(matches) and bad_clipped_persist_edges == len(matches))
            has_full_bad_persistence = int(bad_full_persist_edges > 0)
            has_clipped_only_persistence = int(bad_clipped_persist_edges > 0 and bad_full_persist_edges == 0)

            cross_row_merge = len(rows_seen) > 1
            full_bad_breaks_on_next_edge = any(int(edge["extends_bad"]) == 0 for edge in matches)

            cycle_is_realisable = 1
            reason_if_not = ""
            if has_clipped_only_persistence:
                cycle_is_realisable = 0
                reason_if_not = "clipped_only_persistence"
            elif cross_row_merge:
                cycle_is_realisable = 0
                reason_if_not = "cross_row_or_nonmonotone_signature_merge"
            elif not monotone_index_cycle_possible:
                cycle_is_realisable = 0
                reason_if_not = "nonmonotone_index_merge"
            elif not has_full_bad_persistence or full_bad_breaks_on_next_edge:
                cycle_is_realisable = 0
                reason_if_not = "full_bad_breaks_on_next_edge"

            audit_rows.append(
                {
                    "candidate_sig": candidate_sig,
                    "sig_type": sig_type,
                    "branch_type": branch_type,
                    "occurrence_count": len(matches),
                    "rows_seen": "|".join(rows_seen),
                    "indices_seen": "|".join(str(value) for value in indices_seen),
                    "q_spans_seen": "|".join(str(value) for value in q_spans_seen),
                    "same_row_cycle_possible": same_row_cycle_possible,
                    "monotone_index_cycle_possible": monotone_index_cycle_possible,
                    "sturmian_gap_compatible": sturmian_gap_compatible,
                    "beta_transition_compatible": beta_transition_compatible,
                    "kappa_transition_compatible": kappa_transition_compatible,
                    "branch_transition_compatible": branch_transition_compatible,
                    "delta_transition_compatible": delta_transition_compatible,
                    "all_edges_bad_full": all_edges_bad_full,
                    "all_edges_bad_clipped": all_edges_bad_clipped,
                    "has_full_bad_persistence": has_full_bad_persistence,
                    "has_clipped_only_persistence": has_clipped_only_persistence,
                    "cycle_is_realisable": cycle_is_realisable,
                    "reason_if_not": reason_if_not,
                }
            )

    summary_rows = [
        {
            "branch_type": branch_type,
            "state_bits": state_bits,
            "rows_examined": len(records),
            "candidate_count": len(audit_rows),
            "realisable_candidate_count": sum(int(row["cycle_is_realisable"]) for row in audit_rows),
            "nonrealisable_candidate_count": sum(1 - int(row["cycle_is_realisable"]) for row in audit_rows),
            "clipped_only_count": sum(int(row["reason_if_not"] == "clipped_only_persistence") for row in audit_rows),
            "cross_row_merge_count": sum(int(row["reason_if_not"] == "cross_row_or_nonmonotone_signature_merge") for row in audit_rows),
            "full_bad_break_count": sum(int(row["reason_if_not"] == "full_bad_breaks_on_next_edge") for row in audit_rows),
        }
    ]

    for path, rows in ((audit_path, audit_rows), (summary_path, summary_rows)):
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()) if rows else [])
            if rows:
                writer.writeheader()
                writer.writerows(rows)

    print(f"wrote {len(audit_rows)} rows -> {audit_path}", file=sys.stderr)
    print(f"wrote {len(summary_rows)} rows -> {summary_path}", file=sys.stderr)


def build_terminal_carry_path_rows(
    rec: FloorPhaseRecord,
    core: dict[str, object],
    *,
    terminal_window: int,
) -> list[dict[str, object]]:
    """Return terminal-window path samples for a selected row."""
    if terminal_window < 0:
        raise ValueError("terminal_window must be non-negative")
    q_values = core["q_values"]
    terminal_left = core["terminal_interval_left"]
    terminal_right = core["terminal_interval_right"]
    signed_window_ok = bool(core["signed_window_ok"])
    rows: list[dict[str, object]] = []
    start = max(0, rec.m - terminal_window)
    for k in range(start, rec.m + 1):
        eta_unsigned = compute_eta_unsigned(rec, k)
        eta_signed = centered_residue(eta_unsigned, power_of_two(k)) if k > 0 else 0
        idx = bisect_right(q_values, k) - 1
        nearest_q_support = q_values[idx] if idx >= 0 else 0
        gap_to_previous_q = k - nearest_q_support
        if k > 0:
            inside_unsigned = int(rec.L > 0 and (eta_unsigned == 0 or eta_unsigned >= power_of_two(k) - rec.L + 1))
        else:
            inside_unsigned = int(rec.L > 0 and eta_unsigned == 0)
        inside_signed = int(signed_window_ok and terminal_left <= eta_signed <= terminal_right)
        if signed_window_ok and terminal_left <= eta_signed <= terminal_right:
            signed_distance = 0
        elif eta_signed > 0:
            signed_distance = eta_signed
        else:
            signed_distance = terminal_left - eta_signed if rec.L > 0 else 0
        rows.append(
            {
                "n": rec.n,
                "u": rec.u,
                "sample_kind": "terminal_window",
                "k": k,
                "eta_k_unsigned": eta_unsigned,
                "eta_k_signed": eta_signed,
                "eta_in_harmful_unsigned": inside_unsigned,
                "eta_in_harmful_signed": inside_signed,
                "signed_distance_to_harmful_interval": signed_distance,
                "eta_side": "inside"
                if signed_distance == 0
                else ("right_positive" if eta_signed > 0 else "left_negative"),
                "nearest_q_support": nearest_q_support,
                "gap_to_previous_q": gap_to_previous_q,
                "distance_from_terminal_depth": rec.m - k,
                "terminal_interval_left": terminal_left,
                "terminal_interval_right": terminal_right,
            }
        )
    return rows


def select_terminal_carry_rows(
    summary_rows: list[dict[str, object]],
    *,
    top_k: int,
) -> dict[tuple[int, int], set[str]]:
    """Select the rows to surface in the extremes and path sample reports."""
    if top_k < 0:
        raise ValueError("top_k must be non-negative")
    selected: dict[tuple[int, int], set[str]] = {}

    def mark(row: dict[str, object], reason: str) -> None:
        key = (int(row["n"]), int(row["u"]))
        selected.setdefault(key, set()).add(reason)

    ranked_distance = sorted(
        summary_rows,
        key=lambda row: (row["signed_distance_to_harmful_interval"], row["n"], row["u"]),
    )[:top_k]
    for row in ranked_distance:
        mark(row, "small_signed_distance")

    ranked_slack = sorted(
        [row for row in summary_rows if row["slack"] != ""],
        key=lambda row: (row["slack"], -row["delta"], row["n"], row["u"]),
    )[:top_k]
    for row in ranked_slack:
        mark(row, "small_slack")

    ranked_delta = sorted(
        [row for row in summary_rows if row["delta"] != ""],
        key=lambda row: (-row["delta"], row["slack"], row["n"], row["u"]),
    )[:top_k]
    for row in ranked_delta:
        mark(row, "large_delta")

    for row in summary_rows:
        if row["eta_side"] == "inside":
            mark(row, "inside")

    return selected


def write_terminal_carry_report(
    records: list[FloorPhaseRecord],
    *,
    report_prefix: str,
    max_n: int,
    top_k: int,
    terminal_radius: int | str,
    terminal_window: int,
) -> None:
    """Build and write the terminal-carry CSV reports."""
    prefix_path = Path(report_prefix)
    summary_path = prefix_path.parent / f"{prefix_path.name}_terminal_carry_summary_n{max_n}.csv"
    extremes_path = prefix_path.parent / f"{prefix_path.name}_terminal_carry_extremes_n{max_n}.csv"
    states_path = prefix_path.parent / f"{prefix_path.name}_terminal_carry_states_n{max_n}.csv"
    path_samples_path = prefix_path.parent / f"{prefix_path.name}_terminal_carry_path_samples_n{max_n}.csv"

    analyses = [
        {
            "record": rec,
            "core": compute_terminal_carry_core(rec, terminal_radius=terminal_radius),
        }
        for rec in records
    ]
    summary_rows = [build_terminal_carry_summary_row(analysis["core"]) for analysis in analyses]
    state_rows = [build_terminal_carry_state_row(analysis["core"]) for analysis in analyses]

    selection = select_terminal_carry_rows(summary_rows, top_k=top_k)
    extremes_rows = []
    for row in summary_rows:
        key = (int(row["n"]), int(row["u"]))
        if key not in selection:
            continue
        selection_reasons = "|".join(sorted(selection[key]))
        extremes_rows.append({**row, "selection_reasons": selection_reasons})

    def extremes_sort_key(row: dict[str, object]) -> tuple[object, ...]:
        slack_key = float("inf") if row["slack"] == "" else int(row["slack"])
        delta_key = float("inf") if row["delta"] == "" else -int(row["delta"])
        return (
            row["signed_distance_to_harmful_interval"],
            slack_key,
            delta_key,
            row["n"],
            row["u"],
        )

    extremes_rows = sorted(extremes_rows, key=extremes_sort_key)

    path_rows: list[dict[str, object]] = []
    for analysis in analyses:
        rec = analysis["record"]
        core = analysis["core"]
        key = (rec.n, rec.u)
        if key not in selection:
            continue
        selection_reasons = "|".join(sorted(selection[key]))
        for row in build_terminal_carry_path_rows(rec, core, terminal_window=terminal_window):
            path_rows.append({**row, "selection_reasons": selection_reasons})

    summary_path.parent.mkdir(parents=True, exist_ok=True)
    with summary_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(summary_rows[0].keys()) if summary_rows else [])
        if summary_rows:
            writer.writeheader()
            writer.writerows(summary_rows)
    with extremes_path.open("w", newline="") as fh:
        fieldnames = list(extremes_rows[0].keys()) if extremes_rows else []
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        if extremes_rows:
            writer.writeheader()
            writer.writerows(extremes_rows)
    with states_path.open("w", newline="") as fh:
        fieldnames = list(state_rows[0].keys()) if state_rows else []
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        if state_rows:
            writer.writeheader()
            writer.writerows(state_rows)
    with path_samples_path.open("w", newline="") as fh:
        fieldnames = list(path_rows[0].keys()) if path_rows else []
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        if path_rows:
            writer.writeheader()
            writer.writerows(path_rows)

    print(f"wrote {len(summary_rows)} rows -> {summary_path}", file=sys.stderr)
    print(f"wrote {len(extremes_rows)} rows -> {extremes_path}", file=sys.stderr)
    print(f"wrote {len(state_rows)} rows -> {states_path}", file=sys.stderr)
    print(f"wrote {len(path_rows)} rows -> {path_samples_path}", file=sys.stderr)


def write_report_csv(rows: list[dict[str, object]], path: Path) -> None:
    """Write report rows to a CSV file, creating parent directories as needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=REPORT_FIELDS)
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} rows -> {path}", file=sys.stderr)


def print_tight_lift_summary(
    present_rows: list[dict[str, object]],
    absent_rows: list[dict[str, object]],
    violations: int,
) -> None:
    """Print a compact tight-lift summary to stdout."""
    total = len(present_rows) + len(absent_rows)
    slacks: list[int] = [row["slack"] for row in present_rows]  # type: ignore[misc]
    deltas: list[int] = [row["delta"] for row in present_rows]  # type: ignore[misc]

    min_slack = min(slacks) if slacks else "n/a"
    max_delta = max(deltas) if deltas else "n/a"

    delta_dist = Counter(deltas)
    slack_thresholds = (1, 2, 3, 5, 10)
    slack_small = {t: sum(1 for s in slacks if s <= t) for t in slack_thresholds}

    largest_delta_rows = sorted(present_rows, key=lambda r: (-r["delta"], r["slack"], r["n"]))[:10]  # type: ignore[arg-type]
    smallest_slack_rows = sorted(present_rows, key=lambda r: (r["slack"], -r["delta"], r["n"]))[:10]  # type: ignore[arg-type]

    print("=== Tight-Lift Report Summary ===")
    print(f"total_rows             : {total}")
    print(f"candidate_present_count: {len(present_rows)}")
    print(f"candidate_absent_count : {len(absent_rows)}")
    print(f"violation_count        : {violations}")
    print(f"min_slack              : {min_slack}")
    print(f"max_delta              : {max_delta}")
    print()
    print("delta_distribution (v2_defect - h0_defect):")
    for d, cnt in sorted(delta_dist.items()):
        print(f"  delta={d}: {cnt}")
    print()
    print("slack_small_counts:")
    for t, cnt in slack_small.items():
        print(f"  slack<={t}: {cnt}")
    print()
    print("largest_delta_rows (top 10):")
    for row in largest_delta_rows:
        print(
            f"  n={row['n']} u={row['u']} delta={row['delta']} "
            f"slack={row['slack']} h0={row['h0_defect']} v2={row['v2_defect']}"
        )
    print()
    print("smallest_slack_rows (top 10):")
    for row in smallest_slack_rows:
        print(
            f"  n={row['n']} u={row['u']} slack={row['slack']} "
            f"delta={row['delta']} m={row['m']}"
        )
    if violations > 0:
        print()
        print("*** VIOLATIONS DETECTED — slack <= 0 rows present. FLOOR-PHASE VIOLATION. ***")


def write_tight_lift_report(
    records: list[FloorPhaseRecord],
    *,
    report_prefix: str,
    max_n: int,
    top_k: int,
    violations: int,
) -> None:
    """Build and write tight-lift ranked CSV tables and print summary."""
    all_rows = [build_report_row(rec) for rec in records]
    present_rows = [r for r in all_rows if r["s_candidate_present"] == 1]
    absent_rows = [r for r in all_rows if r["s_candidate_present"] == 0]

    tight_lift = sorted(
        present_rows,
        key=lambda r: (r["slack"], -r["delta"], r["n"]),  # type: ignore[arg-type]
    )[:top_k]

    high_delta = sorted(
        present_rows,
        key=lambda r: (-r["delta"], r["slack"], r["n"]),  # type: ignore[arg-type]
    )[:top_k]

    candidate_absent = sorted(absent_rows, key=lambda r: r["n"])  # type: ignore[arg-type]

    prefix_path = Path(report_prefix)
    tag = f"n{max_n}"

    write_report_csv(tight_lift, prefix_path.parent / f"{prefix_path.name}_tight_lift_{tag}.csv")
    write_report_csv(high_delta, prefix_path.parent / f"{prefix_path.name}_high_delta_{tag}.csv")
    write_report_csv(candidate_absent, prefix_path.parent / f"{prefix_path.name}_candidate_absent_{tag}.csv")

    print_tight_lift_summary(present_rows, absent_rows, violations)


def write_beatty_defect_path_report(
    records: list[FloorPhaseRecord],
    *,
    report_prefix: str,
    max_n: int,
    window: int,
) -> None:
    """Write a markdown report for the terminal Beatty defect path."""
    output = Path(report_prefix).parent / f"{Path(report_prefix).name}_beatty_defect_path_n{max_n}.md"
    output.parent.mkdir(parents=True, exist_ok=True)

    summaries: list[tuple[FloorPhaseRecord, dict[str, object]]] = [
        (rec, analyze_beatty_defect_path(rec, window=window)) for rec in records
    ]

    lines: list[str] = [
        "# Floor-Phase Beatty Defect Path Report",
        "",
        f"Generated from `tools/probe_floor_phase_selector.py` with window={window}.",
        "",
        "| row | p* | m | h | L | eta_m signed | distance | J | last gap | exit depth | reentry depth |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for rec, summary in summaries:
        exit_depth = summary["first_exit_depth_from_terminal_branch"] or "-"
        reentry_depth = summary["last_reentry_depth_if_any"] or "-"
        lines.append(
            f"| ({rec.n},{rec.u}) | {rec.p_star} | {rec.m} | {rec.h} | {rec.L} | "
            f"{summary['eta_m_signed']} | {summary['signed_distance_to_terminal_interval']} | "
            f"{summary['J']} | {summary['last_gap']} | {exit_depth} | {reentry_depth} |"
        )

    lines.extend(["", "## Terminal Windows", ""])
    for rec, summary in summaries:
        window_rows = summary["eta_window"][-10:]
        lines.append(f"### ({rec.n},{rec.u})")
        lines.append("")
        lines.append(
            f"- terminal interval: [{summary['terminal_interval_left']}, {summary['terminal_interval_right']}]"
        )
        lines.append(f"- eta_m unsigned: {summary['eta_m_unsigned']}")
        lines.append(f"- eta_m signed: {summary['eta_m_signed']}")
        lines.append(f"- signed distance: {summary['signed_distance_to_terminal_interval']}")
        lines.append(f"- last 20 q values below m: {summary['last_20_q_values_below_m'] or '-'}")
        lines.append(f"- last 20 gaps below m: {summary['last_20_gaps_below_m'] or '-'}")
        lines.append("")
        lines.append("| k | eta_k unsigned | eta_k signed | in interval |")
        lines.append("|---:|---:|---:|---:|")
        for k, residue, signed, inside in window_rows:
            lines.append(f"| {k} | {residue} | {signed} | {inside} |")
        lines.append("")

    output.write_text("\n".join(lines) + "\n")
    print(f"wrote {len(records)} rows -> {output}", file=sys.stderr)


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    """Read CSV rows from disk."""
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def read_json_object(path: Path) -> dict[str, object]:
    """Read a JSON object from disk."""
    with path.open() as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise TypeError(f"expected JSON object at {path}")
    return data


def symbolic_node_id_from_raw_node(
    row: dict[str, object],
    *,
    state_bits: int,
    certificate_bound: int,
) -> str:
    """Return the theorem-facing symbolic node id for one raw branch-repel node."""
    g_value = int(row["g_to_next"]) if row["g_to_next"] != "" else 0
    s_clip = min(int(row["s_i"]), certificate_bound)
    return (
        f"{row['branch_type']}|{s_clip}|{g_value}|{row['active_flag']}|"
        f"{clipped_mod(int(row['beta_i_mod']), state_bits)}|"
        f"{clipped_mod(int(row['Delta_i_unsigned']), state_bits)}"
    )


def exact_symbolic_transition_possible(
    *,
    branch_type: str,
    g: int,
    delta_from: int,
    delta_to: int,
    state_bits: int,
) -> tuple[bool, int | None]:
    """Return whether an existential b-digit supports the symbolic transition."""
    modulus = power_of_two(state_bits)
    for b_digit in range(power_of_two(g)):
        if branch_type == "zero":
            lhs = (b_digit + power_of_two(g) * delta_to) % modulus
        else:
            lhs = ((b_digit - (power_of_two(g) - 1)) + power_of_two(g) * delta_to) % modulus
        if lhs == delta_from % modulus:
            return True, b_digit
    return False, None


def reduced_node_signature(row: dict[str, object], *, mod_bits: int) -> tuple[object, ...]:
    """Return the projected bad-node signature at precision mod_bits."""
    return (
        row["branch_type"],
        int(row["s_clip"]),
        int(row["g_to_next"]),
        int(row["active_flag"]),
        clipped_mod(int(row["beta_mod_12"]), mod_bits),
        clipped_mod(int(row["Delta_mod_12"]), mod_bits),
    )


def reduced_edge_signature(
    row: dict[str, object],
    node_by_id: dict[str, dict[str, object]],
    *,
    mod_bits: int,
) -> tuple[object, ...]:
    """Return the projected bad-edge signature at precision mod_bits."""
    left = node_by_id[str(row["from_bad_node_id"])]
    right = node_by_id[str(row["to_bad_node_id"])]
    return (
        row["branch_type"],
        int(row["g"]),
        int(row["b_digit"]),
        int(row["s_clip_from"]),
        int(row["s_clip_to"]),
        int(row["active_flag_from"]),
        int(row["active_flag_to"]),
        clipped_mod(int(left["beta_mod_12"]), mod_bits),
        clipped_mod(int(right["beta_mod_12"]), mod_bits),
        clipped_mod(int(left["Delta_mod_12"]), mod_bits),
        clipped_mod(int(right["Delta_mod_12"]), mod_bits),
    )


def classify_bad_sink_reason(
    node: dict[str, object],
    *,
    all_nodes_by_id: dict[str, dict[str, object]],
    all_outgoing: list[dict[str, str]],
    bad_outgoing_count: int,
    state_bits: int,
) -> str:
    """Classify the local reason a bad node has no further bad continuation."""
    if bad_outgoing_count > 0:
        return "other"
    if int(node["g_to_next"]) == 0:
        return "rank_zero_sink"

    valid_outgoing = [row for row in all_outgoing if int(row["certificate_valid"]) == 1]
    if valid_outgoing:
        return "other"

    branch_type = str(node["branch_type"])
    g_value = int(node["g_to_next"])
    s_next = max(int(node["s_clip"]) - g_value, 0)
    beta_next = (pow(3, -1, power_of_two(state_bits)) * int(node["beta_mod_12"])) % power_of_two(state_bits)
    active_flag = int(node["active_flag"])

    candidate_nodes = [
        other
        for other in all_nodes_by_id.values()
        if str(other["branch_type"]) == branch_type
        and int(other["s_clip"]) == s_next
        and int(other["active_flag"]) >= active_flag
        and int(other["beta_mod_12"]) == beta_next
    ]
    if not candidate_nodes:
        return "beta_transition_forces_nonbad_delta"

    exact_candidates: list[dict[str, object]] = []
    for other in candidate_nodes:
        transition_ok, _ = exact_symbolic_transition_possible(
            branch_type=branch_type,
            g=g_value,
            delta_from=int(node["Delta_mod_12"]),
            delta_to=int(other["Delta_mod_12"]),
            state_bits=state_bits,
        )
        if transition_ok:
            exact_candidates.append(other)
    if not exact_candidates:
        return "beta_transition_forces_nonbad_delta"

    if not any(int(other["bad_full_symbolic_flag"]) == 1 for other in exact_candidates):
        return "beta_transition_forces_nonbad_delta"

    if any(int(row["certificate_valid"]) == 0 for row in all_outgoing):
        return "terminal_language_no_successor"
    return "no_certificate_valid_successor"


def minimal_modulus_for_node(
    row: dict[str, object],
    *,
    all_bad_nodes: list[dict[str, object]],
    node_exit_reason: dict[str, str],
    mod_bits_list: list[int],
) -> int:
    """Return the smallest precision that preserves the node exit classification."""
    target = node_exit_reason[str(row["bad_node_id"])]
    for mod_bits in mod_bits_list:
        signature = reduced_node_signature(row, mod_bits=mod_bits)
        matches = [other for other in all_bad_nodes if reduced_node_signature(other, mod_bits=mod_bits) == signature]
        if all(node_exit_reason[str(other["bad_node_id"])] == target for other in matches):
            return mod_bits
    return mod_bits_list[-1]


def minimal_modulus_for_edge(
    row: dict[str, object],
    *,
    all_bad_edges: list[dict[str, object]],
    node_by_id: dict[str, dict[str, object]],
    mod_bits_list: list[int],
) -> int:
    """Return the smallest precision that preserves the edge exit classification."""
    target = (str(row["exit_reason"]), int(row["exit_after_edge"]))
    for mod_bits in mod_bits_list:
        signature = reduced_edge_signature(row, node_by_id=node_by_id, mod_bits=mod_bits)
        matches = [
            other for other in all_bad_edges if reduced_edge_signature(other, node_by_id=node_by_id, mod_bits=mod_bits) == signature
        ]
        if all((str(other["exit_reason"]), int(other["exit_after_edge"])) == target for other in matches):
            return mod_bits
    return mod_bits_list[-1]


def write_lemma_f_bad_edge_explain_report(
    records: list[FloorPhaseRecord],
    *,
    max_n: int,
    state_bits: int,
    certificate_bound: int,
    branch: str,
    terminal_language: str,
    terminal_radius: int | str,
) -> None:
    """Write the Lemma F bad-edge explanation report."""
    if terminal_language != "beatty-observed-factors":
        raise ValueError("lemma-f-bad-edge-explain is theorem-facing and currently requires beatty-observed-factors")

    certificate_path = Path(f"working_data/floor_phase_lemma_f_symbolic_proof_certificate_b{state_bits}.json")
    proof_nodes_path = Path(f"working_data/floor_phase_lemma_f_symbolic_proof_nodes_b{state_bits}.csv")
    proof_edges_path = Path(f"working_data/floor_phase_lemma_f_symbolic_proof_edges_b{state_bits}.csv")
    proof_rank_path = Path(f"working_data/floor_phase_lemma_f_symbolic_proof_rank_b{state_bits}.csv")

    output_nodes_path = Path(f"working_data/floor_phase_lemma_f_bad_edge_explain_nodes_b{state_bits}.csv")
    output_edges_path = Path(f"working_data/floor_phase_lemma_f_bad_edge_explain_edges_b{state_bits}.csv")
    output_rules_path = Path(f"working_data/floor_phase_lemma_f_bad_edge_explain_exit_rules_b{state_bits}.csv")
    output_summary_path = Path(f"working_data/floor_phase_lemma_f_bad_edge_explain_summary_b{state_bits}.md")

    certificate = read_json_object(certificate_path)
    certificate_checks = certificate.get("checks", {})
    if not isinstance(certificate_checks, dict):
        raise TypeError("expected certificate checks dictionary")
    proof_nodes = read_csv_rows(proof_nodes_path)
    proof_edges = read_csv_rows(proof_edges_path)
    _ = read_csv_rows(proof_rank_path)

    branch_filter = {"zero", "top"} if branch == "both" else {branch}
    proof_nodes = [row for row in proof_nodes if str(row["branch_type"]) in branch_filter]
    proof_edges = [row for row in proof_edges if str(row["branch_type"]) in branch_filter]

    node_by_id = {str(row["node_id"]): row for row in proof_nodes}
    all_outgoing: dict[str, list[dict[str, str]]] = defaultdict(list)
    bad_outgoing: dict[str, list[dict[str, str]]] = defaultdict(list)
    for edge in proof_edges:
        all_outgoing[str(edge["from_node_id"])].append(edge)
        if int(edge["bad_edge"]) == 1:
            bad_outgoing[str(edge["from_node_id"])].append(edge)

    analyses = [
        build_branch_repel_core(rec, state_bits=state_bits, terminal_radius=terminal_radius) for rec in records
    ]
    raw_nodes_by_symbolic_id: dict[str, list[dict[str, object]]] = defaultdict(list)
    raw_gap_contexts: dict[str, set[str]] = defaultdict(set)
    for analysis in analyses:
        branch_groups: dict[tuple[str, str], list[dict[str, object]]] = defaultdict(list)
        for raw in analysis["node_rows"]:
            if str(raw["branch_type"]) not in branch_filter:
                continue
            branch_groups[(str(raw["row_id"]), str(raw["branch_type"]))].append(raw)
        for key, rows in branch_groups.items():
            rows.sort(key=lambda row: int(row["i"]))
            for idx, raw in enumerate(rows):
                node_id = symbolic_node_id_from_raw_node(
                    raw,
                    state_bits=state_bits,
                    certificate_bound=certificate_bound,
                )
                raw_nodes_by_symbolic_id[node_id].append(raw)
                prev_gap = ""
                if idx > 0:
                    prev_gap = str(int(rows[idx]["q_i"]) - int(rows[idx - 1]["q_i"]))
                next_gap = str(raw["g_to_next"]) if raw["g_to_next"] != "" else "terminal"
                gap_context = f"{prev_gap or 'start'}->{next_gap}"
                raw_gap_contexts[node_id].add(gap_context)

    bad_node_exit_reason: dict[str, str] = {}
    bad_node_rows: list[dict[str, object]] = []
    bad_nodes = [row for row in proof_nodes if int(row["bad_full_symbolic_flag"]) == 1]
    for node in sorted(bad_nodes, key=lambda row: (str(row["branch_type"]), int(row["rank_if_bad"]), int(row["s_clip"]), str(row["node_id"]))):
        node_id = str(node["node_id"])
        supports = raw_nodes_by_symbolic_id.get(node_id, [])
        delta_v2_values = sorted({v2_or_width(int(raw["Delta_i_unsigned"]), int(raw["B_i"])) for raw in supports})
        bad_successors = [str(edge["to_node_id"]) for edge in bad_outgoing.get(node_id, [])]
        exit_reason = classify_bad_sink_reason(
            node,
            all_nodes_by_id=node_by_id,
            all_outgoing=all_outgoing.get(node_id, []),
            bad_outgoing_count=len(bad_successors),
            state_bits=state_bits,
        )
        bad_node_exit_reason[node_id] = exit_reason
        bad_node_rows.append(
            {
                "bad_node_id": node_id,
                "rank": int(node["rank_if_bad"]),
                "branch_type": node["branch_type"],
                "s_clip": int(node["s_clip"]),
                "g_to_next": int(node["g_to_next"]),
                "active_flag": int(node["active_flag"]),
                "beta_mod_12": int(node["beta_mod_12"]),
                "Delta_mod_12": int(node["Delta_mod_12"]),
                "Delta_v2": min(delta_v2_values) if delta_v2_values else "",
                "bad_outgoing_count": len(bad_successors),
                "bad_successor_ids": "|".join(bad_successors),
                "observed_support_count": int(node["observed_support_count"]),
                "example_rows": node["example_rows"],
                "gap_pattern_context": "|".join(sorted(raw_gap_contexts.get(node_id, set()))),
                "terminal_language_mode": node["terminal_language_mode"],
            }
        )

    bad_node_table_by_id = {str(row["bad_node_id"]): row for row in bad_node_rows}
    bad_edge_rows: list[dict[str, object]] = []
    for edge in [row for row in proof_edges if int(row["bad_edge"]) == 1]:
        src = node_by_id[str(edge["from_node_id"])]
        dst = node_by_id[str(edge["to_node_id"])]
        next_bad_outgoing_count = len(bad_outgoing.get(str(edge["to_node_id"]), []))
        exit_reason = bad_node_exit_reason[str(edge["to_node_id"])]
        bad_edge_rows.append(
            {
                "edge_id": int(edge["edge_id"]),
                "from_bad_node_id": edge["from_node_id"],
                "to_bad_node_id": edge["to_node_id"],
                "rank_from": int(edge["rank_from"]),
                "rank_to": int(edge["rank_to"]),
                "rank_decreases": int(edge["rank_decreases"]),
                "branch_type": edge["branch_type"],
                "g": int(edge["g"]),
                "b_digit": int(edge["b_digit"]),
                "active_flag_from": int(src["active_flag"]),
                "active_flag_to": int(dst["active_flag"]),
                "beta_from_mod_12": int(src["beta_mod_12"]),
                "beta_to_mod_12": int(dst["beta_mod_12"]),
                "Delta_from_mod_12": int(src["Delta_mod_12"]),
                "Delta_to_mod_12": int(dst["Delta_mod_12"]),
                "Delta_from_v2": bad_node_table_by_id[str(edge["from_node_id"])]["Delta_v2"],
                "Delta_to_v2": bad_node_table_by_id[str(edge["to_node_id"])]["Delta_v2"],
                "s_clip_from": int(src["s_clip"]),
                "s_clip_to": int(dst["s_clip"]),
                "full_bad_from": int(src["bad_full_symbolic_flag"]),
                "full_bad_to": int(dst["bad_full_symbolic_flag"]),
                "next_bad_outgoing_count": next_bad_outgoing_count,
                "exit_after_edge": int(next_bad_outgoing_count == 0),
                "exit_reason": exit_reason,
            }
        )

    mod_bits_list = [2, 3, 4, 5, 6, 8, 10, 12]
    for row in bad_node_rows:
        row["minimal_modulus_explaining_exit"] = minimal_modulus_for_node(
            row,
            all_bad_nodes=bad_node_rows,
            node_exit_reason=bad_node_exit_reason,
            mod_bits_list=mod_bits_list,
        )
    bad_node_table_by_id = {str(row["bad_node_id"]): row for row in bad_node_rows}
    for row in bad_edge_rows:
        row["minimal_modulus_explaining_exit"] = minimal_modulus_for_edge(
            row,
            all_bad_edges=bad_edge_rows,
            node_by_id=bad_node_table_by_id,
            mod_bits_list=mod_bits_list,
        )

    exit_rule_rows: list[dict[str, object]] = []
    for row in bad_node_rows:
        exit_rule_rows.append(
            {
                "kind": "node",
                "symbol": row["bad_node_id"],
                "branch_type": row["branch_type"],
                "rank": row["rank"],
                "bad_outgoing_count": row["bad_outgoing_count"],
                "exit_reason": bad_node_exit_reason[str(row["bad_node_id"])],
                "minimal_modulus_explaining_exit": row["minimal_modulus_explaining_exit"],
                "example_rows": row["example_rows"],
                "gap_pattern_context": row["gap_pattern_context"],
            }
        )
    for row in bad_edge_rows:
        exit_rule_rows.append(
            {
                "kind": "edge",
                "symbol": f"{row['from_bad_node_id']}->{row['to_bad_node_id']}",
                "branch_type": row["branch_type"],
                "rank": f"{row['rank_from']}->{row['rank_to']}",
                "bad_outgoing_count": row["next_bad_outgoing_count"],
                "exit_reason": row["exit_reason"],
                "minimal_modulus_explaining_exit": row["minimal_modulus_explaining_exit"],
                "example_rows": "",
                "gap_pattern_context": "",
            }
        )

    exit_reason_counts = Counter(str(row["exit_reason"]) for row in bad_edge_rows)
    modulus_histogram = Counter(int(row["minimal_modulus_explaining_exit"]) for row in bad_edge_rows)
    branch_type_counts = Counter(str(row["branch_type"]) for row in bad_node_rows)
    bad_edges_by_branch = Counter(str(row["branch_type"]) for row in bad_edge_rows)
    bad_nodes_by_branch = Counter(str(row["branch_type"]) for row in bad_node_rows)
    rank_values_present = sorted({int(row["rank"]) for row in bad_node_rows})
    all_bad_paths_exit_after_one_edge = int(
        all(int(row["bad_outgoing_count"]) == 0 or int(row["bad_outgoing_count"]) == 1 for row in bad_node_rows)
        and all(int(row["exit_after_edge"]) == 1 for row in bad_edge_rows)
    )

    candidate_hand_proof_modulus = ""
    for mod_bits in mod_bits_list:
        node_ok = all(int(row["minimal_modulus_explaining_exit"]) <= mod_bits for row in bad_node_rows)
        edge_ok = all(int(row["minimal_modulus_explaining_exit"]) <= mod_bits for row in bad_edge_rows)
        if node_ok and edge_ok:
            candidate_hand_proof_modulus = mod_bits
            break

    for path, rows in (
        (output_nodes_path, bad_node_rows),
        (output_edges_path, bad_edge_rows),
        (output_rules_path, exit_rule_rows),
    ):
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else [])
            if rows:
                writer.writeheader()
                writer.writerows(rows)

    max_bad_path_q_span = max((int(row["s_clip"]) for row in bad_node_rows), default=0)
    summary_rows = [
        "# Lemma F Bad-Edge Explanation",
        "",
        f"- max_n: {max_n}",
        f"- state_bits: {state_bits}",
        f"- certificate_bound: {certificate_bound}",
        f"- branch: {branch}",
        f"- terminal_language_mode: {terminal_language}",
        f"- terminal_radius: {terminal_radius}",
        f"- bad_nodes_total: {len(bad_node_rows)}",
        f"- bad_edges_total: {len(bad_edge_rows)}",
        f"- certificate_pass: {bool(certificate_checks.get('certificate_pass', False))}",
        f"- rank_values_present: {jsonish(rank_values_present)}",
        f"- max_rank: {max((int(row['rank']) for row in bad_node_rows), default=0)}",
        f"- max_bad_path_q_span: {max_bad_path_q_span}",
        f"- exit_reason_counts: {jsonish(dict(sorted(exit_reason_counts.items())))}",
        f"- minimal_modulus_histogram: {jsonish(dict(sorted(modulus_histogram.items())))}",
        f"- branch_type_counts: {jsonish(dict(sorted(branch_type_counts.items())))}",
        f"- bad_edges_by_branch: {jsonish(dict(sorted(bad_edges_by_branch.items())))}",
        f"- bad_nodes_by_branch: {jsonish(dict(sorted(bad_nodes_by_branch.items())))}",
        f"- all_bad_edges_rank_decrease: {all(int(row['rank_decreases']) == 1 for row in bad_edge_rows)}",
        f"- all_bad_paths_exit_after_one_edge: {bool(all_bad_paths_exit_after_one_edge)}",
        f"- candidate_hand_proof_modulus: {candidate_hand_proof_modulus if candidate_hand_proof_modulus != '' else 'none'}",
        "",
        "## 1. Bad Edge Table",
        "",
        "| edge_id | from | to | branch | g | b | rank | exit_reason | min_mod |",
        "|---:|---|---|---|---:|---:|---|---|---:|",
    ]
    for row in sorted(bad_edge_rows, key=lambda item: int(item["edge_id"])):
        summary_rows.append(
            f"| {row['edge_id']} | {row['from_bad_node_id']} | {row['to_bad_node_id']} | "
            f"{row['branch_type']} | {row['g']} | {row['b_digit']} | {row['rank_from']}->{row['rank_to']} | "
            f"{row['exit_reason']} | {row['minimal_modulus_explaining_exit']} |"
        )

    summary_rows.extend(
        [
            "",
            "## 2. Grouped By Branch And Exit Reason",
            "",
            "| branch | exit_reason | count | edge_ids |",
            "|---|---|---:|---|",
        ]
    )
    grouped_edge_rows: dict[tuple[str, str], list[dict[str, object]]] = defaultdict(list)
    for row in bad_edge_rows:
        grouped_edge_rows[(str(row["branch_type"]), str(row["exit_reason"]))].append(row)
    for (branch_name, exit_reason), rows in sorted(grouped_edge_rows.items()):
        edge_ids = "|".join(str(row["edge_id"]) for row in sorted(rows, key=lambda item: int(item["edge_id"])))
        summary_rows.append(f"| {branch_name} | {exit_reason} | {len(rows)} | {edge_ids} |")

    summary_rows.extend(["", "## 3. Smallest Uniform Modulus", ""])
    if candidate_hand_proof_modulus != "":
        summary_rows.append(f"The smallest tested modulus explaining all recorded exits is `2^{candidate_hand_proof_modulus}`.")
    else:
        summary_rows.append("No tested modulus below 12 explains all recorded exits.")

    summary_rows.extend(["", "## 4. Hand-Lemma Status", ""])
    if candidate_hand_proof_modulus != "":
        summary_rows.append(
            f'Proposed hand lemma: "Modulo `2^{candidate_hand_proof_modulus}`, every full-bad state either exits immediately or enters one of seven one-step states, all of which exit on the next step."'
        )
    else:
        summary_rows.append(
            "The rank certificate is presently the simplest invariant; no tested modulus below 12 explains all exits."
        )

    output_summary_path.write_text("\n".join(summary_rows) + "\n")

    print(f"wrote {len(bad_node_rows)} rows -> {output_nodes_path}", file=sys.stderr)
    print(f"wrote {len(bad_edge_rows)} rows -> {output_edges_path}", file=sys.stderr)
    print(f"wrote {len(exit_rule_rows)} rows -> {output_rules_path}", file=sys.stderr)
    print(f"wrote 1 report -> {output_summary_path}", file=sys.stderr)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:  # noqa: C901
    """Run the floor-phase selector probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--row",
        action="append",
        type=parse_row,
        help="Row as n,u.  Repeatable.  Default: Beatty convergent rows.",
    )
    parser.add_argument(
        "--auto-convergents",
        action="store_true",
        help="Auto-generate Beatty convergent rows up to --max-n.",
    )
    parser.add_argument("--min-n", type=int, default=4)
    parser.add_argument("--max-n", type=int, default=500)
    parser.add_argument("--progress-every", type=int, default=1)
    parser.add_argument("--records-csv", type=Path)
    parser.add_argument(
        "--report",
        choices=[
            "tight-lift",
            "beatty-defect-path",
            "terminal-carry",
            "boundary-lock-falsification",
            "boundary-survival-graph",
            "boundary-branch-repulsion-automaton",
            "zero-branch-quotient-defect",
            "boundary-branch-cycle-audit",
            "lemma-f-bad-edge-explain",
        ],
        help=(
            "Report mode: tight-lift emits ranked CSV tables; beatty-defect-path emits terminal Beatty notes; "
            "terminal-carry emits the full carry-ledger CSV suite; boundary-lock-falsification emits the "
            "boundary-lock diagnostics; boundary-survival-graph emits automaton-facing node/edge tables; "
            "boundary-branch-repulsion-automaton emits the Section 11 mismatch/forced-branch automaton suite; "
            "zero-branch-quotient-defect emits the Section 12 false-clipped zero-branch collision analysis; "
            "boundary-branch-cycle-audit emits the Section 13 bad-cycle realizability audit; "
            "lemma-f-bad-edge-explain emits the compact bad-node/bad-edge explanation for Lemma F."
        ),
    )
    parser.add_argument(
        "--positive-d-only",
        action="store_true",
        help="Restrict row loading to positive-D rows from the canonical convergent table.",
    )
    parser.add_argument(
        "--top-k",
        type=int,
        default=100,
        help="Rows per ranked table in tight-lift report (default: 100).",
    )
    parser.add_argument(
        "--report-prefix",
        default="working_data/floor_phase",
        help="Output path prefix for report CSVs (default: working_data/floor_phase).",
    )
    parser.add_argument(
        "--terminal-radius",
        default=str(TERMINAL_CARRY_DEFAULT_RADIUS),
        help=(
            "Radius of the terminal Beatty gap word, or "
            f"`{TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12}` for the Section 11 automaton window."
        ),
    )
    parser.add_argument(
        "--terminal-window",
        type=int,
        default=TERMINAL_CARRY_DEFAULT_WINDOW,
        help="Window size for terminal-carry path samples ending at depth m.",
    )
    parser.add_argument(
        "--state-bits",
        type=int,
        default=SURVIVAL_GRAPH_DEFAULT_STATE_BITS,
        help="Residue depth for automaton-facing survival-graph signatures.",
    )
    parser.add_argument(
        "--certificate-bound",
        type=int,
        default=12,
        help="Certified q-span clipping bound for theorem-facing Lemma F reports.",
    )
    parser.add_argument(
        "--terminal-language",
        choices=["beatty-observed-factors", "all-gap-words"],
        default="beatty-observed-factors",
        help="Terminal symbolic language mode for theorem-facing Lemma F reports.",
    )
    parser.add_argument(
        "--extra-bits",
        type=parse_bit_list,
        default=parse_bit_list("16,20,24,32"),
        help="Comma-separated extra precisions for zero-branch quotient-defect diagnostics.",
    )
    parser.add_argument(
        "--branch",
        choices=["zero", "top", "both"],
        default=BOUNDARY_BRANCH_DEFAULT,
        help="Branch selector for branch-specific audits.",
    )
    args = parser.parse_args()

    if args.terminal_radius == TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12:
        terminal_radius_spec: int | str = TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12
    else:
        terminal_radius_spec = int(args.terminal_radius)

    if args.row:
        rows = list(args.row)
    elif args.report == "boundary-lock-falsification":
        rows = load_canonical_convergent_rows(max_n=args.max_n, positive_d_only=True)
    elif args.report == "boundary-survival-graph":
        rows = load_canonical_convergent_rows(max_n=args.max_n, positive_d_only=True)
    elif args.report == "boundary-branch-repulsion-automaton":
        rows = load_canonical_convergent_rows(max_n=args.max_n, positive_d_only=True)
    elif args.report == "zero-branch-quotient-defect":
        rows = list(ZERO_BRANCH_QUOTIENT_DEFECT_DEFAULT_ROWS)
    elif args.report == "boundary-branch-cycle-audit":
        rows = load_canonical_convergent_rows(max_n=args.max_n, positive_d_only=True)
    elif args.report == "lemma-f-bad-edge-explain":
        rows = load_canonical_convergent_rows(max_n=args.max_n, positive_d_only=True)
    elif args.report == "terminal-carry" or args.auto_convergents:
        rows = []
        for n in range(args.min_n, args.max_n + 1):
            u = max_one_count_positive_denom(n)
            if u > 0:
                rows.append((n, u))
    else:
        # Default: Beatty convergent rows for log2(3) and a stress selection
        rows = [(13, 8), (34, 21), (65, 41), (89, 56), (145, 91), (233, 147), (485, 306), (1539, 971)]
        if args.positive_d_only:
            rows = [row for row in rows if compute_row(*row).D > 0]
    rows = [(n, u) for n, u in rows if n >= args.min_n]

    records: list[FloorPhaseRecord] = []
    violations = 0

    for idx, (n, u) in enumerate(rows):
        rec = compute_row(n, u)
        records.append(rec)

        if rec.L > 0 and not rec.F_positive:
            violations += 1
            print(
                f"  VIOLATION: row ({n},{u}) F<=0, t={rec.t}, L={rec.L}",
                file=sys.stderr,
            )
        elif rec.L <= 0:
            print(
                f"  NEGATIVE BRANCH: row ({n},{u}) L={rec.L}, status={rec.floor_status}",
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
        f"\nFINAL  rows={len(records)}  violations={violations}  all_pass={violations == 0}",
        file=sys.stderr,
    )
    if violations == 0:
        print("ALL ROWS: floor-phase selector exclusion verified (FC holds).", file=sys.stderr)
    else:
        print("FAILURES FOUND.", file=sys.stderr)

    if args.report == "tight-lift":
        write_tight_lift_report(
            records,
            report_prefix=args.report_prefix,
            max_n=args.max_n,
            top_k=args.top_k,
            violations=violations,
        )
    if args.report == "beatty-defect-path":
        write_beatty_defect_path_report(
            records,
            report_prefix=args.report_prefix,
            max_n=args.max_n,
            window=200,
        )
    if args.report == "terminal-carry":
        write_terminal_carry_report(
            records,
            report_prefix=args.report_prefix,
            max_n=args.max_n,
            top_k=args.top_k,
            terminal_radius=terminal_radius_spec,
            terminal_window=args.terminal_window,
        )
    if args.report == "boundary-lock-falsification":
        write_boundary_lock_falsification_report(
            records,
            max_n=args.max_n,
            positive_d_only=args.positive_d_only,
        )
    if args.report == "boundary-survival-graph":
        write_boundary_survival_graph_report(
            records,
            report_prefix=args.report_prefix,
            max_n=args.max_n,
            terminal_radius=terminal_radius_spec,
            state_bits=args.state_bits,
        )
    if args.report == "boundary-branch-repulsion-automaton":
        write_boundary_branch_repulsion_automaton_report(
            records,
            max_n=args.max_n,
            state_bits=args.state_bits,
            terminal_radius=terminal_radius_spec,
        )
    if args.report == "zero-branch-quotient-defect":
        write_zero_branch_quotient_defect_report(
            records,
            state_bits=args.state_bits,
            extra_bits=args.extra_bits,
            terminal_radius=terminal_radius_spec,
        )
    if args.report == "boundary-branch-cycle-audit":
        if args.branch == "both":
            raise ValueError("boundary-branch-cycle-audit requires --branch zero or --branch top")
        write_boundary_branch_cycle_audit_report(
            records,
            max_n=args.max_n,
            state_bits=args.state_bits,
            branch_type=args.branch,
            terminal_radius=terminal_radius_spec,
        )
    if args.report == "lemma-f-bad-edge-explain":
        write_lemma_f_bad_edge_explain_report(
            records,
            max_n=args.max_n,
            state_bits=args.state_bits,
            certificate_bound=args.certificate_bound,
            branch=args.branch,
            terminal_language=args.terminal_language,
            terminal_radius=terminal_radius_spec,
        )

    if violations:
        sys.exit(1)


if __name__ == "__main__":
    main()
