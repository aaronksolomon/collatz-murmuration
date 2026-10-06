"""Exact small-row order ideals and MCC removal diagnostics.

The arithmetic layer has no display dependencies or import-time computation.
All phases mean rho modulo the FULL determinant. Nonzero-phase irreducibility
is a control for geometric mechanisms, never an MCC counterexample.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable, Iterator, Sequence
from dataclasses import dataclass
from fractions import Fraction
from functools import cached_property
from math import comb, gcd


@dataclass(frozen=True)
class Cell:
    gap: int
    t: int
    r: int
    h: int
    mass: int
    a: int
    b: int


@dataclass(frozen=True)
class Row:
    n: int
    u: int

    def __post_init__(self) -> None:
        if type(self.n) is not int or type(self.u) is not int:
            raise ValueError("n and u must be integers")
        if not 0 < self.n - self.u < self.u:
            raise ValueError("Require 0 < z = n - u < u")
        if gcd(self.n, self.u) != 1:
            raise ValueError("This explorer covers coprime rows only; noncoprime rows need sheets")
        if self.D <= 1:
            raise ValueError("Require the positive domain D = 2^n - 3^u > 1")

    @property
    def z(self) -> int:
        return self.n - self.u

    @cached_property
    def D(self) -> int:
        return 2**self.n - 3**self.u

    @cached_property
    def U(self) -> tuple[int, ...]:
        return tuple(t * self.z // self.u for t in range(self.u + 1))

    @cached_property
    def a(self) -> tuple[int, ...]:
        return tuple(self.U[t + 1] - self.U[t] for t in range(self.u))

    @cached_property
    def t_of_r(self) -> tuple[int, ...]:
        inverse = pow(self.z, -1, self.u)
        return tuple(inverse * r % self.u for r in range(self.u))

    @property
    def ideal_count(self) -> int:
        return comb(self.n, self.u) // self.n

    @cached_property
    def cells(self) -> tuple[Cell, ...]:
        cells = []
        for t in range(self.u):
            r = t * self.z % self.u
            for h in range(1, self.U[t] + 1):
                cells.append(
                    Cell(
                        r + self.u * (h - 1),
                        t,
                        r,
                        h,
                        2 ** (t + self.U[t] - h - 2) * 3 ** (self.u - 1 - t),
                        self.U[t] - h + 1,
                        self.u - t,
                    )
                )
        return tuple(sorted(cells, key=lambda c: c.gap))

    @cached_property
    def edges(self) -> tuple[tuple[int, int], ...]:
        """Hasse edges from prerequisite gap to dependent gap."""
        gaps = {c.gap for c in self.cells}
        return tuple((g, g + step) for g in sorted(gaps) for step in (self.z, self.u) if g + step in gaps)

    @cached_property
    def q(self) -> int:
        """Inverse Knight unit: q^u=1/2 and q^z=2/3 modulo D."""
        s = pow(self.u, -1, self.n)
        k = (s * self.u - 1) // self.n
        return pow(pow(2, s, self.D) * pow(3, -k, self.D) % self.D, -1, self.D)


@dataclass(frozen=True)
class Ideal:
    row: Row
    L: tuple[int, ...]

    def __post_init__(self) -> None:
        if not isinstance(self.L, tuple) or len(self.L) != self.row.u + 1:
            raise ValueError("L must be a tuple of u+1 heights, including both zero endpoints")
        if any(type(h) is not int or h < 0 for h in self.L) or self.L[0] != 0 or self.L[-1] != 0:
            raise ValueError("Heights must be nonnegative integers with L[0] = L[u] = 0")
        if any(self.L[t + 1] > self.L[t] + self.row.a[t] for t in range(self.row.u)):
            raise ValueError("Illegal height rise: the corresponding word would have a negative zero gap")

    @cached_property
    def cells(self) -> tuple[Cell, ...]:
        return tuple(c for c in self.row.cells if c.h <= self.L[c.t])

    @cached_property
    def gaps(self) -> frozenset[int]:
        return frozenset(c.gap for c in self.cells)

    @cached_property
    def mask(self) -> int:
        return sum(1 << i for i, c in enumerate(self.row.cells) if c.gap in self.gaps)

    @property
    def H(self) -> tuple[int, ...]:
        return tuple(self.L[t] for t in self.row.t_of_r)

    @property
    def occupancy(self) -> tuple[tuple[int, ...], ...]:
        return tuple(tuple(int(height >= h) for height in self.H) for h in range(1, max(self.H) + 1))

    @property
    def word(self) -> str:
        return "".join("1" + "0" * (self.row.a[t] + self.L[t] - self.L[t + 1]) for t in range(self.row.u))

    @cached_property
    def rho(self) -> int:
        return sum(2 ** (t + self.row.U[t] - self.L[t]) * 3 ** (self.row.u - 1 - t) for t in range(self.row.u))

    @property
    def phase(self) -> int:
        return self.rho % self.row.D

    @property
    def root(self) -> Fraction:
        return Fraction(self.rho, self.row.D)

    @cached_property
    def mass(self) -> int:
        return sum(c.mass for c in self.cells)

    @cached_property
    def bottoms(self) -> tuple[Cell, ...]:
        return tuple(
            c for c in self.cells if c.gap - self.row.u not in self.gaps and c.gap - self.row.z not in self.gaps
        )

    @property
    def exposure(self) -> int:
        return self.mass - min((c.mass for c in self.bottoms), default=0)

    @property
    def exposed(self) -> bool:
        return self.exposure >= self.row.D

    @property
    def core_residue(self) -> int:
        return (1 + (self.row.q - 1) * sum(pow(self.row.q, g, self.row.D) for g in self.gaps)) % self.row.D


def ideal_from_residues(row: Row, heights: Sequence[int]) -> Ideal:
    """Decode residue heights; cross-column legality is still required."""
    if len(heights) != row.u:
        raise ValueError("Supply exactly u residue heights")
    return Ideal(row, tuple(heights[t * row.z % row.u] for t in range(row.u)) + (0,))


def ideal_from_gaps(row: Row, gaps: Sequence[int]) -> Ideal:
    """Reject unknown cells and sets that are not downward closed."""
    selected = set(gaps)
    if any(type(g) is not int for g in selected) or not selected <= {c.gap for c in row.cells}:
        raise ValueError("Unknown gap cell")
    heights = [0] * (row.u + 1)
    for c in row.cells:
        if c.gap in selected:
            heights[c.t] = max(heights[c.t], c.h)
    ideal = Ideal(row, tuple(heights))
    if ideal.gaps != selected:
        raise ValueError("Missing a lower cell in an occupied column")
    return ideal


def contained(child: Ideal, parent: Ideal) -> bool:
    if child.row != parent.row:
        raise ValueError("Containment requires the same row")
    return child.mask & parent.mask == child.mask


def _profiles(row: Row, prefix: tuple[int, ...] = (0,)) -> Iterator[tuple[int, ...]]:
    t = len(prefix) - 1
    if t == row.u - 1:
        yield prefix + (0,)
        return
    for height in range(prefix[-1] + row.a[t] + 1):
        yield from _profiles(row, prefix + (height,))


def iter_ideals(row: Row) -> Iterator[Ideal]:
    """Stream all profiles in lexicographic order; callers own resource ceilings."""
    if row.u > 200:
        raise ValueError("Recursive profile generation supports u <= 200")
    for profile in _profiles(row):
        yield Ideal(row, profile)


def enumerate_ideals(row: Row, *, limit: int = 1024) -> tuple[Ideal, ...]:
    """Bounded, complete single-row enumeration; never silently sample."""
    if type(limit) is not int or not 1 <= limit <= 1024:
        raise ValueError("The interactive enumeration limit must be between 1 and 1024")
    if row.u > 40 or row.ideal_count > limit:
        raise ValueError(f"Row has {row.ideal_count:,} ideals; interactive limit is {limit:,} (u <= 40)")
    return tuple(sorted(iter_ideals(row), key=lambda ideal: (len(ideal.cells), ideal.L)))


@dataclass(frozen=True)
class Removal:
    parent: Ideal
    child: Ideal

    def __post_init__(self) -> None:
        if not self.child.cells or not contained(self.child, self.parent) or self.child == self.parent:
            raise ValueError("Removal must be nonempty, legal, and retain a nonempty proper child")

    @property
    def gaps(self) -> frozenset[int]:
        return self.parent.gaps - self.child.gaps

    @property
    def mass(self) -> int:
        return self.parent.mass - self.child.mass

    @property
    def neutral(self) -> bool:
        return self.mass % self.parent.row.D == 0

    @property
    def corners(self) -> int:
        return sum(g - self.parent.row.u not in self.gaps and g - self.parent.row.z not in self.gaps for g in self.gaps)

    @property
    def bottom_only(self) -> bool:
        """Removal contained in the PARENT's minimal-cell set; legality is not relaxed."""
        return self.gaps <= {c.gap for c in self.parent.bottoms}

    @property
    def retained_bottom_only(self) -> bool:
        """OAC-R21 mechanism: the RETAINED child is a subset of Min(parent)."""
        return self.child.gaps <= {c.gap for c in self.parent.bottoms}

    @property
    def first_crossing(self) -> bool:
        """Inclusion-minimal among upper filters of mass at least D."""
        generators = [
            c
            for c in self.parent.cells
            if c.gap in self.gaps
            and c.gap - self.parent.row.u not in self.gaps
            and c.gap - self.parent.row.z not in self.gaps
        ]
        return self.mass >= self.parent.row.D and all(self.mass - c.mass < self.parent.row.D for c in generators)


def iter_removals(parent: Ideal, ideals: Sequence[Ideal]) -> Iterator[Removal]:
    """Stream removals; the supplied catalog determines completeness."""
    for child in ideals:
        if child.cells and child != parent and contained(child, parent):
            yield Removal(parent, child)


def removals(parent: Ideal, ideals: Sequence[Ideal]) -> tuple[Removal, ...]:
    """Use a complete row catalog to test all nonempty proper retained ideals."""
    return tuple(sorted(iter_removals(parent, ideals), key=lambda F: (F.mass, F.child.L)))


def mechanism_counts(moves: Sequence[Removal], *, corner_limit: int = 2) -> tuple[dict[str, object], ...]:
    if type(corner_limit) is not int or corner_limit < 1:
        raise ValueError("corner_limit must be a positive integer")
    classes = (
        ("All legal removals", list(moves)),
        ("Single cell", [F for F in moves if len(F.gaps) == 1]),
        ("Remove parent-bottom cells only", [F for F in moves if F.bottom_only]),
        ("Retain parent-bottom cells only (OAC-R21)", [F for F in moves if F.retained_bottom_only]),
        ("One corner (principal filter)", [F for F in moves if F.corners == 1]),
        (f"At most {corner_limit} corners", [F for F in moves if F.corners <= corner_limit]),
    )
    return tuple(
        {"mechanism": name, "legal removals": len(group), "neutral removals": sum(F.neutral for F in group)}
        for name, group in classes
    )


def classify_row(ideals: Sequence[Ideal]) -> tuple[dict[str, object], ...]:
    """Classify a complete supplied catalog, including the empty ideal as a descendant.

    Neutral moves here retain nonempty children. Full phase minimality also
    tests the empty ideal, whose occupied phase is usually nonzero.
    """
    _require_complete_catalog(ideals)
    phases: dict[int, list[Ideal]] = defaultdict(list)
    for ideal in ideals:
        phases[ideal.phase].append(ideal)
    records = []
    for index, ideal in enumerate(ideals):
        same_phase = [J for J in phases[ideal.phase] if J != ideal and contained(J, ideal)]
        neutral_count = sum(bool(J.cells) for J in same_phase)
        records.append(
            {
                "id": index,
                "word": ideal.word,
                "cells": len(ideal.cells),
                "phase": ideal.phase,
                "full zero": ideal.phase == 0,
                "mass": ideal.mass,
                "E": ideal.exposure,
                "exposed": ideal.exposed,
                "neutral children": neutral_count,
                "phase minimal": not same_phase,
                "MCC violation": ideal.phase == 0 and ideal.exposed and neutral_count == 0,
            }
        )
    return tuple(records)


def mcc_status(records: Sequence[dict[str, object]]) -> str:
    zeros = sum(bool(r["full zero"]) for r in records)
    exposed = sum(bool(r["full zero"] and r["exposed"]) for r in records)
    violations = sum(bool(r["MCC violation"]) for r in records)
    if not zeros:
        return "Vacuous MCC check: this row has no full-zero parents. Nonzero-phase controls only."
    if not exposed:
        return f"Vacuous MCC check: {zeros} full-zero parents, none exposed. No-wrap exclusion is separate."
    return f"{exposed} exposed full-zero parents; {violations} exact finite MCC violations. No extrapolation."


def test_claim(
    ideals: Sequence[Ideal],
    *,
    premise: Callable[[Ideal], bool],
    allowed: Callable[[Removal], bool],
) -> tuple[dict[str, object], ...]:
    """Test premise(I) => exists a neutral allowed removal, in the supplied catalog.

    Only a COMPLETE row catalog licenses a counterexample disposition. A
    caller-defined premise does not automatically inherit MCC's hypotheses.
    """
    _require_complete_catalog(ideals)
    records = []
    for index, parent in enumerate(ideals):
        if not premise(parent):
            continue
        witness = next((F for F in iter_removals(parent, ideals) if F.neutral and allowed(F)), None)
        records.append(
            {
                "id": index,
                "word": parent.word,
                "phase": parent.phase,
                "full zero": parent.phase == 0,
                "exposed": parent.exposed,
                "status": "witnessed" if witness else "counterexample to supplied claim",
                "witness child": witness.child.word if witness else None,
                "removed gaps": tuple(sorted(witness.gaps)) if witness else None,
            }
        )
    return tuple(records)


def _require_complete_catalog(ideals: Sequence[Ideal]) -> None:
    if not ideals:
        raise ValueError("A complete row catalog must include at least the empty ideal")
    row = ideals[0].row
    if (
        len(ideals) != row.ideal_count
        or len({ideal.L for ideal in ideals}) != len(ideals)
        or any(ideal.row != row for ideal in ideals)
    ):
        raise ValueError(
            "Counterexample and phase-minimality tests require a complete, duplicate-free single-row catalog"
        )


@dataclass(frozen=True)
class Claim:
    """A named premise => existence of an allowed NEUTRAL proper removal."""

    name: str
    premise: Callable[[Ideal], bool]
    allowed: Callable[[Removal], bool]


def standard_claims(corner_limit: int = 2) -> tuple[Claim, ...]:
    if type(corner_limit) is not int or corner_limit < 1:
        raise ValueError("corner_limit must be a positive integer")
    return (
        Claim("MCC", lambda ideal: ideal.phase == 0 and ideal.exposed, lambda F: True),
        Claim("Exposure alone", lambda ideal: ideal.exposed, lambda F: True),
        Claim("Single-cell completion", lambda ideal: ideal.exposed, lambda F: len(F.gaps) == 1),
        Claim("One-corner completion", lambda ideal: ideal.exposed, lambda F: F.corners == 1),
        Claim(
            "Retained-bottom completion (known false in general)",
            lambda ideal: ideal.exposed,
            lambda F: F.retained_bottom_only,
        ),
        Claim("Remove-bottom completion (separate control)", lambda ideal: ideal.exposed, lambda F: F.bottom_only),
        Claim(
            f"At-most-{corner_limit}-corner completion",
            lambda ideal: ideal.exposed,
            lambda F: F.corners <= corner_limit,
        ),
    )
