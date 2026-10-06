"""Pure helpers for bounded common-parent descent controls.

Contained-child enumeration is complete only when its iterator is exhausted.
None of these helpers asserts that a parent has zero phase.
"""

from collections.abc import Iterator
from random import Random

from collatz.mcc import Ideal, Row, ideal_from_gaps


def iter_subideals(parent: Ideal) -> Iterator[Ideal]:
    """Yield every legal contained ideal once, including empty and unchanged."""
    if parent.row.u > 200:
        raise ValueError("Recursive contained-profile generation supports u <= 200")

    def profiles(prefix: tuple[int, ...]) -> Iterator[tuple[int, ...]]:
        t = len(prefix) - 1
        if t == parent.row.u - 1:
            yield prefix + (0,)
            return
        upper = min(parent.L[t + 1], prefix[-1] + parent.row.a[t])
        for height in range(upper + 1):
            yield from profiles(prefix + (height,))

    for profile in profiles((0,)):
        yield Ideal(parent.row, profile)


def effective_physical_heights(parent: Ideal) -> tuple[int, ...]:
    """DX-R17 effective heights in physical word order, including even starts."""
    heights = []
    for t in range(parent.row.u):
        height = parent.L[t]
        gap = parent.row.a[t] + height - parent.L[t + 1]
        heights.append(height)
        heights.extend(height + 1 - k for k in range(1, gap + 1))
    return tuple(heights)


def legal_growth_parent(row: Row, cells: int, rng: Random) -> Ideal:
    """Grow a legal ideal by uniformly choosing each next available cell.

    This distribution is not uniform over ideals. The caller owns the seed,
    attempt order, and durable recording of every accepted or rejected shape.
    """
    if type(cells) is not int or not 0 <= cells <= len(row.cells):
        raise ValueError("cells must be an integer between zero and the gap-poset size")
    ambient = {cell.gap for cell in row.cells}
    selected: set[int] = set()
    for _ in range(cells):
        choices = [
            cell.gap
            for cell in row.cells
            if cell.gap not in selected
            and all(cell.gap - step not in ambient or cell.gap - step in selected for step in (row.z, row.u))
        ]
        selected.add(rng.choice(choices))
    return ideal_from_gaps(row, sorted(selected))
