"""Layer 1 rotation-coding and Sturmian cylinder mechanics.

Implements support positions, support gaps, cylinder intervals, the CF parent,
active phase, and semiconvergent chain for the Layer 1 explainer notebook.
"""

from __future__ import annotations

import math
from fractions import Fraction

from collatz.cycle_bounds import convergents_and_semiconvergents, log2_three_bounds

_LOG2_3_LOWER, _LOG2_3_UPPER, _LAMBDA_LOWER, _LAMBDA_UPPER = log2_three_bounds(40)
_LAMBDA = float(_LAMBDA_LOWER + _LAMBDA_UPPER) / 2  # log₂3 ≈ 1.58496


def beatty_support(n: int, u: int) -> list[int]:
    """Return the Beatty support positions σ_j = ⌊j·n/u⌋ for j = 0, …, u−1."""
    return [j * n // u for j in range(u)]


def support_gaps(n: int, u: int) -> list[int]:
    """Return support gaps g_j = σ_{j+1} − σ_j for j = 0, …, u−2.

    In the near-critical window (1 < n/u < 2), all gaps are in {1, 2}.
    """
    sigma = beatty_support(n, u)
    return [sigma[j + 1] - sigma[j] for j in range(u - 1)]


def fractional_phases(n: int, u: int) -> list[float]:
    """Return fractional phases {j·n/u mod 1} for j = 0, …, u−1."""
    return [(j * n / u) % 1.0 for j in range(u)]


def cf_parent(n: int, u: int) -> tuple[int, int]:
    """Return (P, Q_par) with Q_par·n − P·u = 1 (the CF Farey parent of n/u).

    Raises ValueError if no such parent exists (row is not determinant-one).
    """
    # Extended Euclidean: find Q_par, P with Q_par*n - P*u = 1
    # Equivalent to finding the inverse of n mod u
    r, old_r = u, n % u
    s, old_s = 0, 1
    while old_r:
        q = r // old_r
        r, old_r = old_r, r - q * old_r
        s, old_s = old_s, s - q * old_s
    if r != 1:
        raise ValueError(f"gcd(n mod u, u) = {r} ≠ 1; row ({n},{u}) has no CF parent")
    # Invariant: r ≡ s*(n%u) (mod u).  When r=1, s is the inverse of n mod u.
    Q_par = s % u
    P = (Q_par * n - 1) // u
    return P, Q_par


def active_phase(n: int, u: int) -> int:
    """Return the active phase p = P + 2 for the determinant-one parent of (n, u)."""
    P, _ = cf_parent(n, u)
    return P + 2


def main_cylinder_width(n: int, u: int) -> int:
    """Return the main cylinder width M = 8u − 5n.

    Positive iff n/u ∈ (11/7, 8/5), the near-critical theorem window.
    """
    return 8 * u - 5 * n


def semiconvergent_chain(
    n0: int, u0: int, depth: int
) -> list[tuple[int, int]]:
    """Return the semiconvergent chain (n_k, u_k) for k = 0, …, depth.

    The chain is defined by (n_k, u_k) = (n0 + k·P, u0 + k·Q_par) where
    (P, Q_par) is the CF parent of (n0, u0).  Every row in the chain has the
    same CF parent and the same determinant-one property Q_par·n_k − P·u_k = 1.
    """
    P, Q_par = cf_parent(n0, u0)
    return [(n0 + k * P, u0 + k * Q_par) for k in range(depth + 1)]


# ── Wall-depth and neighborhood ───────────────────────────────────────────────

def integer_depth(j: int, n: int, u: int) -> int:
    """Return δ = d_j − (n − u), the determinant depth at support index j.

    d_j = j·n − ⌊j·n/u⌋·u  is the gap-phase integer coordinate.
    δ = 0 is the left wall of the main cylinder; δ = M − 1 is the right wall.
    """
    d_j = j * n - (j * n // u) * u
    return d_j - (n - u)


def wall_zone(j: int, n: int, u: int) -> str:
    """Return the radius-3 wall-neighborhood word at support index j.

    Returns one of '2122121', '2212121', '2212122', or 'other'.
    Requires 3/2 < n/u < 8/5 (the near-critical window) for the
    three-zone partition to be complete.
    """
    delta = integer_depth(j, n, u)
    M = 8 * u - 5 * n
    if 3 * u - 2 * n <= delta < 0:
        return "2122121"
    elif 0 <= delta < M:
        return "2212121"
    elif M <= delta < 5 * u - 3 * n:
        return "2212122"
    return "other"


# ── Positive-defect analysis ──────────────────────────────────────────────────

def defect_survival(Delta: int, n: int, u: int) -> tuple[bool, int, int]:
    """Check same-cylinder survival for positive-defect offset Δ = u_max − u.

    Returns (survives, δ_Δ, M_Δ) where:
      δ_Δ = 1 + P·Δ  (perturbed determinant depth)
      M_Δ = M_0 − 8·Δ  (perturbed cylinder width)
      survives iff 0 ≤ δ_Δ < M_Δ, equivalently (P+8)·Δ < M_0 − 1
    """
    P, _ = cf_parent(n, u)
    M0 = main_cylinder_width(n, u)
    delta_d = 1 + P * Delta
    M_d = M0 - 8 * Delta
    survives = M_d > 0 and (P + 8) * Delta < M0 - 1
    return survives, delta_d, M_d


def arrival_region(
    P: int, Q: int, A: int, B: int, Delta: int
) -> tuple[int, int]:
    """Return (k_cyl, k_CFsmall) for positive-defect offset Δ on chain (A,B,P,Q).

    The wide-window same-cylinder region is k_cyl ≤ k < k_CFsmall.
    Chain: (n_k, u_k) = (A + k·P, B + k·Q) with Q·A − P·B = 1.
    """
    import math
    numer = (P + 8) * Delta + 1 - (8 * B - 5 * A)
    denom = 8 * Q - 5 * P   # > 0 when P/Q < 8/5
    k_cyl = math.ceil(numer / denom) if denom > 0 else 10**9
    k_cfs = math.ceil(P * Delta + (Q + Delta - B) / Q)
    return k_cyl, k_cfs


def cf_small_classify(delta: int, J: int, u: int) -> bool:
    """Return True if this is a CF-small occurrence: δ·J < u.

    When True, P/J approximates n/u at convergent/semiconvergent quality.
    """
    return delta * J < u
