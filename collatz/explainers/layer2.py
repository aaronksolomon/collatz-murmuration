"""Layer 2 clearance, active interval, and forbidden-arc computations.

These functions support the Layer 2 explainer notebook.  The underlying
mathematics is in abc-layer2-results.md and abc-layer2-work-02.md.
"""

from __future__ import annotations

import math
from fractions import Fraction

from collatz.ab_green import ab_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector, cycle_coordinate_vector


_LOG2_3 = math.log2(3)
_ALPHA = math.log(2) / math.log(3)   # α = log_3(2)


def ab_floor(n: int, u: int) -> Fraction:
    """Return the exact AB row floor m_A = min_j x_j(b_AB)."""
    profile = ab_cocycle_profile(n, u)
    return profile.floor_coordinate


def parent_anchor_constants(n: int, u: int) -> tuple[int, int]:
    """Return (Π*, C*) — the parent-anchor segment multiplier and offset.

    Defined by q_2(Q) = (2^P · q_p(Q) − C*) / Π* where p = P+2 is the
    active phase and t = 2 is the comparison phase.
    """
    raise NotImplementedError(
        "parent_anchor_constants: requires segment transport — implement during Layer 2 build"
    )


def clearance_psi(n: int, u: int, h: int) -> float:
    """Return the normalized clearance Ψ(h) = μ·m_A − x_2 − χ.

    Ψ < 0 implies the active interval H_p is empty (no integer cycle exists).
    """
    raise NotImplementedError(
        "clearance_psi: requires parent_anchor_constants — implement during Layer 2 build"
    )


def three_term_decomposition(n: int, u: int, h: int) -> dict[str, float]:
    """Return {G_prof, sigma_delta, T_drift, Psi} for the three-term decomposition.

    Ψ_Δ = Ψ_0 − (G_prof + μ_Δ·σ_Δ + T_drift).
    """
    raise NotImplementedError(
        "three_term_decomposition: requires profile response machinery — implement during Layer 2 build"
    )


def dangerous_lengths(n: int, u: int) -> list[int]:
    """Return the set D of dangerous lengths L for row (n, u).

    L ∈ D iff ⌊p* + λ(L − L*)⌋ = ⌊Lα⌋, where (L*, p*) is the active
    supporting point of the affine barrier.
    """
    raise NotImplementedError(
        "dangerous_lengths: affine-barrier set — implement during Layer 2 build"
    )


def forbidden_arc_radius(n: int, u: int) -> float:
    """Return R = max_{L ∈ D} {Lα} — the radius of the forbidden intercept arc.

    The forbidden arc [0, R) on the unit circle is the union of all arcs J_L
    for L ∈ D.  An intercept β is admissible iff β ∉ [0, R).
    """
    raise NotImplementedError(
        "forbidden_arc_radius: requires dangerous_lengths — implement during Layer 2 build"
    )
