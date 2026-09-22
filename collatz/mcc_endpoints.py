"""Exact rational endpoint diagnostics; no parent sampling or child enumeration."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable, Mapping
from fractions import Fraction
from typing import Any

from collatz.mcc import Ideal, contained
from collatz.mcc_prefix import rational_step


class ModelError(ArithmeticError):
    def __init__(self, message: str, **witness: Any) -> None:
        super().__init__(message)
        self.witness = dict(message=message, **witness)


def fraction(value: Fraction | int) -> dict[str, int]:
    value = Fraction(value)
    return dict(numerator=value.numerator, denominator=value.denominator)


def defect_interval(parent: Ideal, multiplier: int) -> dict[str, Any]:
    """Integer interval of permitted defects, with zero explicitly excluded."""
    if type(multiplier) is not int or multiplier < 1:
        raise ValueError("multiplier must be a positive integer")
    scale, target = 2**parent.row.n, multiplier * parent.row.D
    lower, upper = -(target // scale), (parent.exposure - target) // scale
    intervals = []
    if lower <= min(upper, -1):
        intervals.append([lower, min(upper, -1)])
    if max(lower, 1) <= upper:
        intervals.append([max(lower, 1), upper])
    return dict(
        lower=lower,
        upper=upper,
        nonzero_intervals=intervals,
        nonzero_count=sum(b - a + 1 for a, b in intervals),
        nonclosing_capacity=bool(intervals),
    )


def child_from_word(parent: Ideal, word: str) -> Ideal:
    row = parent.row
    if len(word) != row.n or set(word) - {"0", "1"} or word.count("1") != row.u:
        raise ModelError("Admitted word has the wrong composition", word=word)
    positions = [j for j, bit in enumerate(word) if bit == "1"]
    profile = tuple(t + row.U[t] - j for t, j in enumerate(positions)) + (0,)
    try:
        child = Ideal(row, profile)
    except ValueError as exc:
        raise ModelError("Admitted word reconstructed an illegal child", word=word, L=profile) from exc
    direct = sum(2**j * 3 ** (row.u - 1 - t) for t, j in enumerate(positions))
    if child.word != word or not contained(child, parent) or child.rho != direct:
        raise ModelError("Admitted word/containment/numerator disagrees", word=word, L=profile)
    return child


def period_record(parent: Ideal, multiplier: int, word: str, endpoint: Fraction) -> dict[str, Any]:
    child = child_from_word(parent, word)
    delta = child.rho - parent.rho
    removed = sum(cell.mass for cell in parent.cells if cell.gap not in child.gaps)
    start = parent.root + 4 * multiplier
    predicted = Fraction(4 * (removed - multiplier * parent.row.D), 2**parent.row.n)
    if delta != 4 * removed or removed != parent.mass - child.mass or endpoint - start != predicted:
        raise ModelError(
            "Word mass or affine identity disagrees",
            m=multiplier,
            word=word,
            R=removed,
            numerator_difference=delta,
            start=fraction(start),
            endpoint=fraction(endpoint),
            predicted_difference=fraction(predicted),
        )
    return dict(
        L=child.L,
        word=word,
        rho=child.rho,
        phase=child.phase,
        R=removed,
        empty=not child.cells,
        unchanged=child == parent,
        proper=0 < child.mass < parent.mass,
        neutral_at_m=removed == multiplier * parent.row.D,
        mass_identity=True,
        affine_identity=True,
    )


def _matched_endpoint(parent: Ideal, multiplier: int, record: dict[str, Any], endpoint: Fraction) -> None:
    child = record["child"]
    removed = child["R"]
    target = (endpoint - parent.root) / 4
    predicted = Fraction(3**parent.row.u * multiplier + removed, 2**parent.row.n)
    if target != predicted or target.denominator != 1:
        raise ModelError("Matched endpoint integrality disagrees", m=multiplier, target=fraction(target))
    fixed = endpoint == parent.root + 4 * multiplier
    if fixed != child["neutral_at_m"]:
        raise ModelError("Fixed/neutral equivalence disagrees", m=multiplier, child=child)
    record.update(endpoint_multiplier=target.numerator, fixed=fixed, defect=target.numerator - multiplier)
    if child["empty"]:
        record["classification"] = "empty_child_match"
        return
    maximum = parent.exposure // parent.row.D
    if not 1 <= target <= maximum or abs(target - multiplier) > parent.exposure // 2**parent.row.n:
        raise ModelError("Nonempty matched endpoint exceeds exposure bounds", m=multiplier, target=fraction(target))
    record.update(edge=True, classification="fixed_match" if fixed else "nonempty_nonclosing_match")


def trace_trial(
    parent: Ideal,
    multiplier: int,
    *,
    before_step: Callable[[], None] | None = None,
    on_step: Callable[[dict[str, Any]], None] | None = None,
) -> dict[str, Any]:
    if type(multiplier) is not int or not 1 <= multiplier <= parent.exposure // parent.row.D:
        raise ValueError("multiplier must lie in the bounded candidate interval")
    value = parent.root + 4 * multiplier
    record: dict[str, Any] = dict(
        m=multiplier,
        start=fraction(value),
        prefix="",
        depth=0,
        failure=None,
        first_bad=None,
        child=None,
        period_end=None,
        endpoint_multiplier=None,
        fixed=False,
        edge=False,
        matched=False,
        classification="first_word_failure",
        capacity=defect_interval(parent, multiplier),
    )
    ones = upper = 0
    endpoint = None
    for length in range(1, parent.row.n + 3):
        if before_step is not None:
            before_step()
        bit, value = rational_step(value)
        record["prefix"] += str(bit)
        record.update(depth=length, end=fraction(value))
        ones += bit
        upper += int(parent.word[length - 1]) if length <= parent.row.n else 0
        _check_prefix(parent, record, ones, upper, length, bit)
        if length == parent.row.n and record["failure"] is None:
            endpoint = value
            record.update(child=period_record(parent, multiplier, record["prefix"], value), period_end=fraction(value))
        if on_step is not None:
            on_step(dict(record))
        if record["failure"] is not None:
            return record
    if endpoint is None:
        raise ModelError("Matched trial has no complete first period", m=multiplier)
    record["matched"] = True
    _matched_endpoint(parent, multiplier, record, endpoint)
    return record


def _check_prefix(parent: Ideal, record: dict[str, Any], ones: int, upper: int, length: int, bit: int) -> None:
    if length <= 2 and bit != 1:
        raise ModelError("Mandatory initial 11 failed", **record)
    if length <= parent.row.n:
        lower = (length * parent.row.u + parent.row.n - 1) // parent.row.n
        if not lower <= ones <= upper:
            record.update(failure="prefix_lower" if ones < lower else "prefix_upper", first_bad=length)
    elif bit != int(record["prefix"][length - parent.row.n - 1]):
        record.update(failure="return_parity", classification="return_bit_failure")


def orbit_records(parent: Ideal) -> tuple[list[dict[str, Any]], list[dict[str, int]]]:
    value, odd = parent.root, 0
    maximum = parent.exposure // parent.row.D
    records, landings = [], []
    for j, expected in enumerate(parent.word):
        offset = (value - parent.root) / 4
        divides = (3**odd - 2**j) % parent.root.denominator == 0
        available = j > 0 and offset.denominator == 1 and 1 <= offset <= maximum
        records.append(
            dict(
                j=j,
                state=fraction(value),
                odd_departures=odd,
                offset=fraction(offset),
                denominator_condition=divides,
                available=available,
            )
        )
        if available:
            if not divides:
                raise ModelError("Parent landing slot violates denominator condition", j=j)
            landings.append(dict(j=j, m=offset.numerator))
        bit, value = rational_step(value)
        if bit != int(expected):
            raise ModelError("Parent orbit parity disagrees", j=j, bit=bit, expected=expected)
        odd += bit
    if value != parent.root:
        raise ModelError("Parent orbit does not return", endpoint=fraction(value))
    return records, landings


def endpoint_edges(
    parent: Ideal,
    trials: Mapping[int, dict[str, Any]],
    landings: list[dict[str, int]],
    *,
    complete: bool,
) -> list[dict[str, Any]]:
    by_target: dict[int, list[int]] = defaultdict(list)
    for slot in landings:
        by_target[slot["m"]].append(slot["j"])
    edges = []
    for m, trial in sorted(trials.items()):
        if not trial["edge"]:
            continue
        target = trial["endpoint_multiplier"]
        observed = trials.get(target)
        if complete and observed is None:
            raise ModelError("Completed parent is missing an endpoint target", m=m, target=target)
        positions = by_target[target]
        _check_landing_clock(parent, m, observed, positions)
        edges.append(
            dict(
                m=m,
                target=target,
                target_class=observed["classification"] if observed else "unknown",
                parent_complete=complete,
                landing_positions=positions,
                landing=bool(positions),
                target_first_bad=observed["first_bad"] if observed else None,
                defect=trial["defect"],
                R=trial["child"]["R"],
            )
        )
    return edges


def _check_landing_clock(parent: Ideal, m: int, observed: dict | None, positions: list[int]) -> None:
    if observed is None:
        return
    for j in positions:
        bad = observed["first_bad"]
        if bad is None or not 2 < bad <= parent.row.n - j < parent.row.n:
            raise ModelError("RR-R28 landing clock disagrees", m=m, j=j, target=observed)


def complete_graph(
    edges: list[dict[str, Any]], trials: Mapping[int, dict[str, Any]], *, check_budget: Callable[[], None] | None = None
) -> dict[str, Any]:
    """Graph-only routine; the caller certifies the complete multiplier interval."""
    mapping = {edge["m"]: edge["target"] for edge in edges}
    fibers: dict[int, list[int]] = defaultdict(list)
    for source, target in mapping.items():
        fibers[target].append(source)
    paths, cycles = [], set()
    for source in sorted(mapping):
        if check_budget is not None:
            check_budget()
        path, positions = [], {}
        current = source
        while current in mapping and current not in positions:
            if check_budget is not None:
                check_budget()
            positions[current] = len(path)
            path.append(current)
            current = mapping[current]
        if current in positions:
            cycle = path[positions[current] :]
            first = cycle.index(min(cycle))
            canonical = tuple(cycle[first:] + cycle[:first])
            cycles.add(canonical)
            paths.append(dict(source=source, path=path, terminal=current, terminal_class="cycle"))
        else:
            paths.append(
                dict(source=source, path=path, terminal=current, terminal_class=trials[current]["classification"])
            )
    return dict(
        collisions=[
            dict(target=t, sources=sorted(ss), target_class=trials[t]["classification"])
            for t, ss in sorted(fibers.items())
            if len(ss) > 1
        ],
        cycles=[list(cycle) for cycle in sorted(cycles)],
        paths=paths,
        max_indegree=max(map(len, fibers.values()), default=0),
    )
