"""Exact odd-denominator trajectories and physical-prefix observation costs."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable
from fractions import Fraction

from collatz.mcc import Ideal


def rational_step(value: Fraction) -> tuple[int, Fraction]:
    """Use reduced-numerator parity, defined only for odd denominators."""
    if value.denominator % 2 == 0:
        raise ValueError("The rational parity map requires an odd denominator")
    bit = value.numerator % 2
    return bit, (3 * value + 1) / 2 if bit else value / 2


def close_bits(u: int) -> int:
    if u < 1:
        raise ValueError("u must be positive")
    bits = 1
    while 3 * 2**bits < u:
        bits += 1
    return bits


def corridor_counts(parent: Ideal, depth: int) -> tuple[dict[int, int], ...]:
    """Count prefixes by one-count, without enumerating children or words."""
    if not 0 <= depth <= parent.row.n:
        raise ValueError("depth must lie between zero and n")
    counts = {0: 1}
    levels = [counts]
    upper = 0
    for length, bit in enumerate(parent.word[:depth], 1):
        upper += int(bit)
        lower = (length * parent.row.u + parent.row.n - 1) // parent.row.n
        counts = {
            ones: counts.get(ones, 0) + counts.get(ones - 1, 0)
            for ones in range(lower, upper + 1)
            if counts.get(ones, 0) + counts.get(ones - 1, 0)
        }
        levels.append(counts)
    return tuple(levels)


def early_bottoms(parent: Ideal, depth: int) -> int:
    return sum(
        parent.row.a[t - 1] == 1 and parent.L[t] > 0 and t + parent.row.U[t] <= depth for t in range(1, parent.row.u)
    )


def entrance(prefix: str) -> int:
    """The unique integer entrance residue for a specified parity prefix."""
    if not prefix or set(prefix) - {"0", "1"}:
        raise ValueError("A nonempty binary prefix is required")
    multiplier, offset = 1, 0
    for position, bit in enumerate(prefix):
        if bit == "1":
            multiplier *= 3
            offset = 3 * offset + 2**position
    modulus = 2 ** len(prefix)
    return -offset * pow(multiplier, -1, modulus) % modulus


def progression(root: Fraction, prefix: str, maximum: int) -> tuple[int, int, int]:
    """Return modulus, multiplier residue, and its occupancy in [1,maximum]."""
    if len(prefix) < 2 or maximum < 1 or root.denominator % 2 == 0:
        raise ValueError("Require depth >= 2, a positive maximum, and odd denominator")
    modulus = 2 ** len(prefix)
    root_residue = root.numerator * pow(root.denominator, -1, modulus) % modulus
    difference = entrance(prefix) - root_residue
    if difference % 4:
        raise ValueError("Prefix and root must share their first two parity bits")
    period = modulus // 4
    residue = (difference // 4) % period
    first = residue or period
    count = max(0, 1 + (maximum - first) // period)
    return period, residue, count


def observation_tree(trials: Iterable[dict]) -> dict:
    """Keep every occupied query prefix after known 11, including unary nodes."""
    nodes: dict[str, list[int]] = defaultdict(list)
    edges: dict[tuple[str, str], list[int]] = defaultdict(list)
    leaves: dict[tuple[str, bool], list[int]] = defaultdict(list)
    depth = 2
    for trial in trials:
        prefix, multiplier = trial["prefix"], trial["m"]
        if not prefix.startswith("11") or len(prefix) < 3:
            raise ValueError("A recorded trial must extend the known prefix 11")
        depth = max(depth, len(prefix))
        for length in range(2, len(prefix)):
            nodes[prefix[:length]].append(multiplier)
            edges[prefix[:length], prefix[: length + 1]].append(multiplier)
        leaves[prefix, trial["accepted"]].append(multiplier)
    return dict(
        C=len(nodes),
        R=sum(not accepted for _, accepted in leaves),
        d=depth,
        accepting_leaves=sum(accepted for _, accepted in leaves),
        nodes=[dict(prefix=prefix, multipliers=values) for prefix, values in sorted(nodes.items())],
        edges=[
            dict(source=source, target=target, bit=int(target[-1]), multipliers=values)
            for (source, target), values in sorted(edges.items())
        ],
        leaves=[
            dict(prefix=prefix, accepted=accepted, multipliers=values)
            for (prefix, accepted), values in sorted(leaves.items())
        ],
    )
