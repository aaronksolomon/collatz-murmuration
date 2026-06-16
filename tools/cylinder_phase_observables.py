"""Shared cylinder-phase observables for Collatz parity words."""
# ruff: noqa: E402

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import isfinite, log2

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import affine_for_parity_vector, parity_vector_to_int
from tools.probe_window_visibility_measure import ceil_div, visibility_lower_bound
from tools.profile_parity_cylinders import parity_cylinder_residue


@dataclass(frozen=True)
class PhaseMetrics:
    """Cylinder phase and nearest visible lift metrics for one rooted word."""

    root: int
    word: tuple[int, ...]
    residue: int
    modulus: int
    fixed_point: Fraction
    fixed_point_bits: float
    residue_bits: float
    lower_bound: int
    lower_bound_bits: float
    nearest_lift_index: int
    nearest_start: int
    terminal: int
    entry_bits: float
    entry_excess_bits: float
    fixed_gap_bits: float
    phase_distance: Fraction
    phase_bits: float
    return_bits: float
    relative_gap_log2: float

    @property
    def word_int(self) -> int:
        """Return fixed-width encoding of the rooted word."""
        return parity_vector_to_int(self.word)


def rotate(word: tuple[int, ...], root: int) -> tuple[int, ...]:
    """Return cyclic rotation rooted at ``root``."""
    return word[root:] + word[:root]


def log2_fraction(value: Fraction) -> float:
    """Return base-2 logarithm of a positive fraction."""
    if value <= 0:
        raise ValueError("value must be positive")
    return log2(value.numerator) - log2(value.denominator)


def log2_positive_int(value: int) -> float:
    """Return base-2 logarithm of a positive integer."""
    if value <= 0:
        raise ValueError("value must be positive")
    return log2(value)


def format_float(value: float, *, digits: int = 3) -> str:
    """Format finite floats compactly."""
    if value == float("inf"):
        return "inf"
    if value == float("-inf"):
        return "-inf"
    if not isfinite(value):
        return "-"
    return f"{value:.{digits}f}"


def nearest_integer(value: Fraction) -> int:
    """Return nearest integer to a rational, tie-breaking downward."""
    floor_value = value.numerator // value.denominator
    candidates = (floor_value, floor_value + 1)
    return min(candidates, key=lambda item: (abs(value - item), item))


def return_bits_for_pair(start: int, terminal: int) -> tuple[float, float]:
    """Return ``(return_bits, relative_gap_log2)`` for an endpoint pair."""
    gap = abs(terminal - start)
    if gap == 0:
        return float("inf"), float("-inf")
    relative_gap_log2 = log2_positive_int(gap) - log2_positive_int(min(start, terminal))
    return -relative_gap_log2, relative_gap_log2


def phase_metrics_for_rooted_word(
    rooted_word: tuple[int, ...],
    *,
    root: int,
    floor_value: int,
) -> PhaseMetrics | None:
    """Return cylinder-phase observables for one rooted word.

    The exact fixed point is ``x*``.  Starts realizing the rooted parity word
    lie in the residue class ``r mod 2^n``.  The phase distance is measured in
    lift-index units:

    ``dist((x* - r) / 2^n, Z)``.

    Nearest visible entry additionally enforces the prefix visibility floor.
    """
    affine = affine_for_parity_vector(rooted_word)
    if affine.fixed_point_denominator <= 0:
        return None
    fixed_point = affine.fixed_point()
    if fixed_point <= 0:
        return None
    residue = parity_cylinder_residue(rooted_word)
    modulus = affine.denominator
    lower_bound = visibility_lower_bound(rooted_word, floor_value=floor_value)
    min_lift_index = ceil_div(max(1, lower_bound) - residue, modulus)
    target_lift = (fixed_point - residue) / modulus
    nearest_unconstrained = nearest_integer(target_lift)
    nearest_lift_index = max(min_lift_index, nearest_unconstrained)
    if nearest_lift_index > min_lift_index:
        lower_candidate = nearest_lift_index - 1
        if lower_candidate >= min_lift_index and abs(target_lift - lower_candidate) <= abs(
            target_lift - nearest_lift_index
        ):
            nearest_lift_index = lower_candidate
    nearest_start = residue + nearest_lift_index * modulus
    if nearest_start <= 0:
        return None
    terminal = (affine.coefficient * nearest_start + affine.offset) // affine.denominator
    return_bits, relative_gap_log2 = return_bits_for_pair(nearest_start, terminal)
    phase_distance = abs(target_lift - nearest_integer(target_lift))
    phase_bits = float("inf") if phase_distance == 0 else -log2_fraction(phase_distance)
    fixed_gap = abs(Fraction(nearest_start) - fixed_point)
    fixed_gap_bits = float("-inf") if fixed_gap == 0 else log2_fraction(fixed_gap)
    fixed_point_bits = log2_fraction(fixed_point)
    residue_bits = log2_positive_int(residue) if residue > 0 else float("-inf")
    entry_bits = log2_positive_int(nearest_start)
    return PhaseMetrics(
        root=root,
        word=rooted_word,
        residue=residue,
        modulus=modulus,
        fixed_point=fixed_point,
        fixed_point_bits=fixed_point_bits,
        residue_bits=residue_bits,
        lower_bound=lower_bound,
        lower_bound_bits=log2_positive_int(lower_bound),
        nearest_lift_index=nearest_lift_index,
        nearest_start=nearest_start,
        terminal=terminal,
        entry_bits=entry_bits,
        entry_excess_bits=entry_bits - fixed_point_bits,
        fixed_gap_bits=fixed_gap_bits,
        phase_distance=phase_distance,
        phase_bits=phase_bits,
        return_bits=return_bits,
        relative_gap_log2=relative_gap_log2,
    )


def phase_metrics_for_roots(
    word: tuple[int, ...],
    *,
    floor_value: int,
    root_mode: str = "all",
    preferred_root: int | None = None,
) -> tuple[PhaseMetrics, ...]:
    """Return phase observables for requested cyclic roots."""
    if root_mode == "preferred":
        if preferred_root is None:
            raise ValueError("preferred_root is required for root_mode='preferred'")
        roots = (preferred_root,)
    elif root_mode == "all":
        roots = range(len(word))
    else:
        raise ValueError("root_mode must be 'all' or 'preferred'")
    return tuple(
        metrics
        for root in roots
        if (
            metrics := phase_metrics_for_rooted_word(
                rotate(word, root),
                root=root,
                floor_value=floor_value,
            )
        )
        is not None
    )


def best_phase_root(metrics: tuple[PhaseMetrics, ...]) -> PhaseMetrics | None:
    """Return strongest fixed-point cylinder phase root."""
    if not metrics:
        return None
    return max(metrics, key=lambda item: (item.phase_bits, item.return_bits, -item.entry_bits))


def best_entry_root(metrics: tuple[PhaseMetrics, ...]) -> PhaseMetrics | None:
    """Return lowest-entry root."""
    if not metrics:
        return None
    return min(metrics, key=lambda item: (item.entry_bits, -item.return_bits))


def best_return_root(metrics: tuple[PhaseMetrics, ...]) -> PhaseMetrics | None:
    """Return strongest nearest-lift return root."""
    if not metrics:
        return None
    return max(metrics, key=lambda item: (item.return_bits, item.phase_bits, -item.entry_bits))
