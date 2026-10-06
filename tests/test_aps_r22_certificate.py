"""Exact regression checks for the finite APS-R22 unit-seam certificate."""

from __future__ import annotations

import math


def test_aps_r22_seam_charge_and_maximal_cokernel_order() -> None:
    denominator = 2**27 - 3**17
    seam_charge = 3**4 + 4 * 3**3 * (-2) + (4 * 2) * 3**2 + (4 * 2 * 4 * 2)
    assert denominator == 5_077_565
    assert seam_charge == 1
    assert math.gcd(2**19, denominator) == 1
    assert denominator // math.gcd(2**19, denominator) == denominator


def test_aps_r22_open_seam_repair_is_exact_and_positive() -> None:
    increments = (1, 0, 1, 0, 1)
    mismatch = (1, -2, 1, 0, 1)
    correction = (-138, -104, -154, -116, -174, -131)
    pseudo_parent = (395, 297, 444, 334, 502, 378)
    repaired = tuple(left + right for left, right in zip(pseudo_parent, correction, strict=True))
    image = tuple(2 ** (increments[t] + 1) * correction[t + 1] - 3 * correction[t] for t in range(len(increments)))
    assert image == tuple(-2 * value for value in mismatch)
    assert repaired == (257, 193, 290, 218, 328, 247)
    assert min(repaired) > 0
