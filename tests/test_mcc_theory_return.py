"""Exact named calibrations and algebra checks for the 2026-09-18 theory return.

This is not a reproduction of the external claimed exhaustive panel. All
fixtures are explicit; no searches or new sampled domains are run here.
"""

from fractions import Fraction
from itertools import product

import pytest

from collatz.mcc import Removal, Row, ideal_from_gaps
from collatz.mcc_theory import eroded_ideal, erosion_checksum, neutral_pair_control, relative_response


def _rho(n: int, u: int, heights: tuple[int, ...]) -> int:
    return sum(2 ** (t + t * (n - u) // u - heights[t]) * 3 ** (u - 1 - t) for t in range(u))


def test_signed_atom_by_component_factorization() -> None:
    heights = (0, 0, 1, 1, 1, 1, 2, 0)
    n, u, z = 11, 7, 4
    a = tuple((t + 1) * z // u - t * z // u for t in range(u))
    word = "".join("1" + "0" * (a[t] + heights[t] - heights[t + 1]) for t in range(u))
    assert word == "11110111000"
    weights = {
        t * z % u + u * (h - 1): 2 ** (t + t * z // u - h - 2) * 3 ** (u - 1 - t)
        for t in range(u)
        for h in range(1, heights[t] + 1)
    }
    assert weights == {1: 81, 2: 72, 3: 64, 5: 54, 6: 48, 10: 32}
    assert _rho(n, u, heights) == 2363 == -139 * (-17)
    assert _rho(n, u, (0,) * 8) - 4 * sum(weights.values()) == 2363
    masses = {a + b for a, b in product((0, 54, 135), (0, 32, 80, 96, 144, 152, 216))}
    assert len(masses) == 21
    assert 139 not in masses and 278 not in masses
    assert 287 in masses and 287 == 351 - min(weights[g] for g in (1, 2, 3))


def test_received_positive_pair_and_integral_nonzero_phase_response() -> None:
    parent, child = neutral_pair_control()
    move = Removal(parent, child)
    assert (parent.rho, child.rho) == (240396043, 341947343)
    assert parent.phase == child.phase == 1750488
    assert move.mass == 5 * parent.row.D and move.corners == 6
    response = relative_response(parent, child)
    assert response == (20, 30, 45, 34, 51, 77, 58, 87, 131, 99, 149, 56, 84, 126, 189, 142, 213)
    for t, c in enumerate(response):
        g = parent.row.a[t] + parent.L[t] - parent.L[t + 1]
        assert 2 ** (g + 1) * response[(t + 1) % parent.row.u] - 3 * c == 2 ** (parent.L[t] - child.L[t]) - 1
    assert relative_response(parent, parent) == (0,) * 17
    with pytest.raises(ValueError):
        relative_response(child, parent)


@pytest.mark.parametrize("layers", [0, 1, 2, 3, 4])
def test_erosion_checksum_and_recurrence(layers: int) -> None:
    parent, _ = neutral_pair_control()
    child = eroded_ideal(parent, layers)
    checksum = erosion_checksum(parent, layers)
    assert child.rho == 2**layers * parent.rho - checksum
    omega = tuple(2 ** (t + parent.row.U[t]) * 3 ** (parent.row.u - 1 - t) for t in range(parent.row.u))
    assert erosion_checksum(parent, layers + 1) == 2 * checksum + sum(
        omega[t] for t in range(parent.row.u) if parent.L[t] <= layers
    )
    # Nonzero parent: neutrality needs (2^h-1)rho, not a bare zero checksum.
    assert ((child.rho - parent.rho) % parent.row.D == 0) == (
        ((2**layers - 1) * parent.rho - checksum) % parent.row.D == 0
    )


def test_layer_validation_and_nonzero_phase_checksum_scope() -> None:
    parent = ideal_from_gaps(Row(8, 5), [1, 2, 4])
    with pytest.raises(ValueError):
        eroded_ideal(parent, -1)
    with pytest.raises(ValueError):
        eroded_ideal(parent, 1.0)
    assert eroded_ideal(parent, 0) == parent
    assert eroded_ideal(parent, 100).mass == 0


def test_first_last_contact_and_depth_on_fixed_neutral_pair() -> None:
    parent, child = neutral_pair_control()
    k = tuple(a - b for a, b in zip(parent.L, child.L, strict=True))
    first = next(t for t, v in enumerate(k) if v)
    last = max(t for t, v in enumerate(k) if v)
    j = first + parent.row.U[first] - parent.L[first]
    carry = Removal(parent, child).mass // parent.row.D
    assert (carry & -carry).bit_length() - 1 == j - 2
    assert carry % 3 ** (parent.row.u - 1 - last) == 0
    assert 4 * carry < (2 ** max(k) - 1) * parent.root


def test_nonperiodic_telescope_does_not_assume_closure() -> None:
    parent, child = neutral_pair_control()
    k = tuple(a - b for a, b in zip(parent.L, child.L, strict=True))
    # Arbitrary initial response; most choices do not give an integral terminal.
    for initial in (4, 8, 20):
        state = Fraction(initial)
        for t in range(parent.row.u):
            gap = parent.row.a[t] + parent.L[t] - parent.L[t + 1]
            state = (3 * state + 2 ** k[t] - 1) / 2 ** (gap + 1)
        mass = Removal(parent, child).mass
        assert mass - Fraction(initial, 4) * parent.row.D == 2 ** (parent.row.n - 2) * (state - initial)
    assert state == initial  # initial=20 is the supplied neutral pair's root response.
