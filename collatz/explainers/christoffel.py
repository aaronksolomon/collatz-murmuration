"""Layer 2 binary run-skeleton and centered-walk mechanics.

Implements the Christoffel binary skeleton c_i, the centered walk C_j,
the endpoint-root set E_{ρ*}, and the reflected cut index i_h.
"""

from __future__ import annotations

import math

from collatz.cycles import ab_counts, uniform_ab_parity_vector


def lambda_star() -> float:
    """Return ρ* − 2 where ρ* = log(4/3) / log(9/8).

    This is the critical slope of the centered walk: a Christoffel binary
    word of density λ* has zero drift, placing it exactly at the threshold
    between contracting and expanding run multipliers.
    """
    return math.log(4 / 3) / math.log(9 / 8) - 2


def ab_run_skeleton(n: int, u: int) -> list[int]:
    """Return the binary run skeleton c = (c_0, …, c_{N-1}) with c_i ∈ {0, 1}.

    In the theorem window 11/7 < n/u < 8/5, every A-block run has length 1
    (a_i = 1) and every B-block run has length b_i = 2 + c_i.  The skeleton
    c encodes only the extra B step: c_i = 0 means a BB·A run, c_i = 1 means
    a BBB·A run.

    Length of c: N = 2n − 3u  (= number of A-blocks = number of runs).
    Number of 1s: M = 8u − 5n (= main cylinder width).
    """
    word = uniform_ab_parity_vector(n, u)
    bits = list(word)
    length = len(bits)
    skeleton: list[int] = []
    j = 0
    b_run = 0
    while j < length:
        if bits[j] == 1 and bits[(j + 1) % length] == 1:
            b_run += 1
            j += 1
        elif bits[j] == 1 and bits[(j + 1) % length] == 0:
            # end of B-block sequence followed by A-block
            # b_run+1 B-blocks, then 1 A-block → c_i = b_run - 1  (extra Bs beyond 2)
            skeleton.append(max(0, b_run - 1))
            b_run = 0
            j += 2  # skip the 0 of the A-block
        else:
            j += 1
    return skeleton


def centered_walk(c: list[int], lam: float | None = None) -> list[float]:
    """Return the lifted centered walk C_j for binary skeleton c.

    C_0 = 0 and C_{j+1} = C_j + c_j − λ*, giving a walk with zero expected
    drift when the density of 1s in c equals λ*.  The endpoint-root condition
    requires C_m to be the strict global minimum over 0 < t ≤ m.
    """
    if lam is None:
        lam = lambda_star()
    walk = [0.0]
    for ci in c:
        walk.append(walk[-1] + ci - lam)
    return walk


def is_endpoint_root(c: list[int], i: int, lam: float | None = None) -> bool:
    """Return True iff run index i is an endpoint root of the skeleton c.

    Root i is in E_{ρ*} iff the walk rooted at i has its full-cycle endpoint
    m as the strict minimum: C_{i+m} < C_{i+t} for all 0 < t < m.
    """
    if lam is None:
        lam = lambda_star()
    m = len(c)
    # Rooted walk: W_i(t) = sum_{r=0}^{t-1} c_{(i+r) mod m} − λ*·t
    endpoint_val = sum(c[(i + r) % m] - lam for r in range(m))
    for t in range(1, m):
        partial = sum(c[(i + r) % m] - lam for r in range(t))
        if partial <= endpoint_val:
            return False
    return True


def endpoint_root_set(c: list[int], lam: float | None = None) -> list[int]:
    """Return all endpoint-root indices i ∈ {0, …, m−1} for skeleton c."""
    return [i for i in range(len(c)) if is_endpoint_root(c, i, lam)]


def reflected_cut_index(n: int, u: int, h: int) -> int:
    """Return the run-skeleton index i_h for entrance offset h.

    The reflected parent-anchor cut maps the triangular-address geometry to
    a specific A→B transition valley in the run skeleton.  This stub returns
    the value computed from the determinant-one parent and entrance offset.
    """
    raise NotImplementedError(
        "reflected_cut_index: Layer 2 formal proof — implement during Layer 2 notebook build"
    )
