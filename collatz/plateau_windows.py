"""Arithmetic-window diagnostics for Knight-ordered bridge plateaux."""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class PlateauWindowDiagnostics:
    """Exact local-defect and modular-window data for one bridge."""

    step: int
    defect: tuple[int, ...]
    window_starts: tuple[int, ...]
    window_sums: tuple[int, ...]
    window_active: tuple[bool, ...]

    @property
    def local_support_count(self) -> int:
        """Return the number of nonzero temporal bridge increments."""
        return sum(value != 0 for value in self.defect)

    @property
    def active_window_count(self) -> int:
        """Return the number of interior Knight windows meeting the defect support."""
        return sum(self.window_active)

    @property
    def cancellation_count(self) -> int:
        """Return the active interior windows whose signed sum vanishes."""
        return sum(active and value == 0 for active, value in zip(self.window_active, self.window_sums))

    @property
    def window_l1(self) -> int:
        """Return the total absolute imbalance of the interior Knight windows."""
        return sum(abs(value) for value in self.window_sums)

    @property
    def plateau_count(self) -> int:
        """Return the linear Knight plateau count."""
        return 1 + sum(value != 0 for value in self.window_sums)


def bridge_defect(bridge: Sequence[int]) -> tuple[int, ...]:
    """Return the signed bridge increments ``L[t + 1] - L[t]``."""
    if len(bridge) < 3:
        raise ValueError("bridge must contain at least two phases and a closing endpoint")
    if bridge[0] != 0 or bridge[-1] != 0:
        raise ValueError("bridge must have zero endpoints")
    if any(value < 0 for value in bridge):
        raise ValueError("bridge heights must be nonnegative")
    return tuple(bridge[index + 1] - bridge[index] for index in range(len(bridge) - 1))


def analyze_plateau_windows(
    bridge: Sequence[int],
    *,
    u: int,
    z: int,
) -> PlateauWindowDiagnostics:
    """Return the exact length-``s`` window diagnostics, where ``s*z = 1 mod u``.

    Only the ``u - 1`` adjacent differences in the linear Knight profile are
    retained. The omitted edge is the wrap from the last Knight coordinate to
    coordinate zero.
    """
    if u < 2 or not 0 < z < u:
        raise ValueError("require u >= 2 and 0 < z < u")
    if math.gcd(u, z) != 1:
        raise ValueError("Knight ordering requires gcd(u, z) = 1")
    if len(bridge) != u + 1:
        raise ValueError("bridge must have length u + 1")

    defect = bridge_defect(bridge)
    step = pow(z, -1, u)
    starts = tuple((step * (residue - 1)) % u for residue in range(1, u))
    windows = tuple(tuple((start + offset) % u for offset in range(step)) for start in starts)
    window_sums = tuple(sum(defect[index] for index in window) for window in windows)
    window_active = tuple(any(defect[index] != 0 for index in window) for window in windows)

    knight_heights = tuple(bridge[(step * residue) % u] for residue in range(u))
    knight_differences = tuple(knight_heights[residue] - knight_heights[residue - 1] for residue in range(1, u))
    if window_sums != knight_differences:
        raise ArithmeticError("modular window sums do not match adjacent Knight heights")

    return PlateauWindowDiagnostics(
        step=step,
        defect=defect,
        window_starts=starts,
        window_sums=window_sums,
        window_active=window_active,
    )
