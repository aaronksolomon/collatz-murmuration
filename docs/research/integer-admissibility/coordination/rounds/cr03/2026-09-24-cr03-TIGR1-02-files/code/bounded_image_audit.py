#!/usr/bin/env python3
"""Exact bounded innovation-image test and independently enumerated facet audit.

The analytic routine is linear in the number of SG4 pairs for the two
mechanical ratios. The audit enumerates only its preregistered small polytopes;
it does not search Collatz roots, rows, or integer cycles.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
import hashlib
from itertools import combinations, product
import json
from math import gcd
from pathlib import Path
import platform
import sys
import time
from typing import Any, Iterator, Sequence, TextIO


class AuditFailure(RuntimeError):
    pass


def require(ok: bool, label: str, **data: Any) -> None:
    if not ok:
        raise AuditFailure(json.dumps({"label": label, **data}, default=str))


def emit(out: TextIO, kind: str, **data: Any) -> None:
    record = {"kind": kind, **data}
    out.write(json.dumps(record, sort_keys=True, default=str) + "\n")
    out.flush()
    print(json.dumps(record, sort_keys=True, default=str), flush=True)


@dataclass(frozen=True)
class Extreme:
    value: F
    point: tuple[F, ...]
    repair: F
    odd_vertex: tuple[int, ...] | None


@dataclass(frozen=True)
class ImageTest:
    feasible: bool
    reason: str
    target_balance: F
    lower_bounds: tuple[F, ...]
    minimum: Extreme | None = None
    maximum: Extreme | None = None
    low_probabilities: tuple[F, ...] | None = None
    high_probabilities: tuple[F, ...] | None = None


def odd_nearest(v: Sequence[F]) -> tuple[tuple[int, ...], F]:
    if not v:
        raise ValueError("The parity vector must be nonempty.")
    bits = [int(x > F(1, 2)) for x in v]
    if sum(bits) % 2 == 0:
        j = min(range(len(v)), key=lambda i: abs(1 - 2 * v[i]))
        bits[j] = 1 - bits[j]
    distance = sum((abs(x - bit) for x, bit in zip(v, bits)), F(0))
    return tuple(bits), distance


def parity_box_extreme(lower: Sequence[F], coefficients: Sequence[F],
                       maximize: bool) -> Extreme:
    """BL-R: exact objective extremum, including the single violated parity cut."""
    m = len(lower)
    if m == 0 or len(coefficients) != m:
        raise ValueError("Lengths must match and be positive.")
    if any(x < 0 or x > 1 for x in lower):
        raise ValueError("Invalid lower bound.")
    if m % 2 and sum(lower) > m - 1:
        raise ValueError("The parity box is empty.")
    if any(c not in (F(1, 5), F(-1, 7)) for c in coefficients):
        raise ValueError("This implementation uses the two SG4 mechanical ratios.")
    at_upper = [(c > 0) == maximize for c in coefficients]
    point = [F(1) if high else x for x, high in zip(lower, at_upper)]
    odd, distance = odd_nearest(point)
    if distance >= 1:
        return Extreme(sum((c * z for c, z in zip(coefficients, point)), F(0)),
                       tuple(point), F(0), None)
    needed = 1 - distance
    cost = F(0)
    # Only two costs: take 1/7 before 1/5. No sorting with an m log m cost.
    for tier in (F(1, 7), F(1, 5)):
        for j in range(m):
            direction = -1 if at_upper[j] else 1
            if abs(coefficients[j]) != tier or direction * (1 - 2 * odd[j]) != 1:
                continue
            take = min(needed, 1 - lower[j])
            point[j] += direction * take
            needed -= take
            cost += tier * take
            if not needed:
                break
        if not needed:
            break
    require(needed == 0, "parity repair capacity", lower=lower, coefficients=coefficients)
    value = sum((c * z for c, z in zip(coefficients, point)), F(0))
    return Extreme(value, tuple(point), cost, odd)


def innovation_image_test(a: Sequence[F], b: Sequence[F],
                          d: Sequence[F]) -> ImageTest:
    """Return the exact BL-I criterion and common source means when feasible.

Inputs are exact rational coefficients and target innovations relative to the
all-length-one source. Positive a,b must have b/a in {2/3,4/3}. A successful
return is an exact legal-face image certificate, not by itself a full R1
integer-root/anchor certificate.
"""
    m = len(a)
    if m == 0 or len(b) != m or len(d) != m:
        raise ValueError("All vectors must have the same positive length.")
    aa, bb, dd = tuple(map(F, a)), tuple(map(F, b)), tuple(map(F, d))
    if any(x <= 0 or y <= 0 or y / x not in (F(2, 3), F(4, 3))
           for x, y in zip(aa, bb)):
        raise ValueError("Expected positive SG4 coefficients with a mechanical ratio.")
    lower = tuple(max(w / x, -w / y, F(0)) for x, y, w in zip(aa, bb, dd))
    c = tuple((x - y) / (x + y) for x, y in zip(aa, bb))
    s = sum((2 * w / (x + y) for x, y, w in zip(aa, bb, dd)), F(0))
    if any(x > 1 for x in lower):
        return ImageTest(False, "local range", s, lower)
    if m % 2 and sum(lower) > m - 1:
        return ImageTest(False, "empty parity box", s, lower)
    lo = parity_box_extreme(lower, c, False)
    hi = parity_box_extreme(lower, c, True)
    if not lo.value <= s <= hi.value:
        return ImageTest(False, "correlated parity envelope", s, lower, lo, hi)
    weight = F(0) if hi.value == lo.value else (s - lo.value) / (hi.value - lo.value)
    z = tuple((1 - weight) * x + weight * y for x, y in zip(lo.point, hi.point))
    low = tuple((w + y * zz) / (x + y) for x, y, w, zz in zip(aa, bb, dd, z))
    high = tuple((x * zz - w) / (x + y) for x, y, w, zz in zip(aa, bb, dd, z))
    return ImageTest(True, "exact legal-face image", s, lower, lo, hi, low, high)


def determinant(matrix: list[list[int]]) -> int:
    n = len(matrix)
    if n == 0:
        return 1
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    if n == 3:
        a, b, c = matrix[0]
        d, e, f = matrix[1]
        g, h, i = matrix[2]
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    raise ValueError("The bounded facet audit needs cofactors of order at most three.")


def actual_image_vertices(ratios: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    """Independent integer vertices in scaled coordinates 3*d_j/A_j."""
    m = len(ratios)
    return tuple(tuple(3 if t == 0 else 0 if t == 1 else -r
                       for t, r in zip(ts, ratios))
                 for ts in product(range(3), repeat=m) if sum(ts) == m)


def image_facets(vertices: tuple[tuple[int, ...], ...]) -> tuple[set[tuple[tuple[int, ...], int]], int, int]:
    m = len(vertices[0])
    facets: set[tuple[tuple[int, ...], int]] = set()
    candidates = dots = 0
    for points in combinations(vertices, m):
        candidates += 1
        rows = [[x - y for x, y in zip(p, points[0])] for p in points[1:]]
        normal = tuple((-1) ** j * determinant([[row[k] for k in range(m) if k != j]
                                                for row in rows]) for j in range(m))
        if not any(normal):
            continue
        bound = sum(x * y for x, y in zip(normal, points[0]))
        vals = [sum(x * y for x, y in zip(normal, v)) - bound for v in vertices]
        dots += len(vertices)
        if min(vals) < 0 < max(vals):
            continue
        require(min(vals) != max(vals), "full dimensional image")
        if min(vals) >= 0:
            normal, bound = tuple(-x for x in normal), -bound
        div = 0
        for value in (*normal, bound):
            div = gcd(div, abs(value))
        facets.add((tuple(x // div for x in normal), bound // div))
    require(bool(facets), "nonempty facet list")
    return facets, candidates, dots


def verify_certificate(answer: ImageTest, a: tuple[F, ...], b: tuple[F, ...],
                       d: tuple[F, ...]) -> None:
    if not answer.feasible:
        return
    low, high = answer.low_probabilities, answer.high_probabilities
    require(low is not None and high is not None, "missing positive certificate")
    z = tuple(x + y for x, y in zip(low, high))
    require(all(x >= 0 and y >= 0 and x + y <= 1 for x, y in zip(low, high)),
            "probability rows")
    require(sum(low) == sum(high), "exact histogram balance")
    require(all(x * p - y * q == target for x, y, p, q, target in zip(a, b, low, high, d)),
            "same required innovations")
    for odd in product((0, 1), repeat=len(a)):
        if sum(odd) % 2:
            require(sum(abs(x - bit) for x, bit in zip(z, odd)) >= 1,
                    "full legal-support parity", z=z, odd=odd)
    y1 = tuple((1 + p) / 2 for p in low)
    y2 = tuple(1 - q / 2 for q in high)
    require(sum(y1) + sum(y2) == F(3 * len(a), 2), "fixed dyadic histogram sum")


def oriented_matchings(remaining: tuple[int, ...], counts: tuple[int, ...]) -> Iterator[tuple[int, ...]]:
    if not remaining:
        yield counts
        return
    i, rest = remaining[0], remaining[1:]
    yield from oriented_matchings(rest, counts)
    for j in rest:
        others = tuple(k for k in rest if k != j)
        for left, right in ((0, 2), (2, 0)):
            changed = list(counts)
            changed[i], changed[j] = left, right
            yield from oriented_matchings(others, tuple(changed))


def audit(out: TextIO) -> None:
    start = time.monotonic()
    matching_visits = 0
    for m in range(1, 9):
        observed: set[tuple[int, ...]] = set()
        visits = 0
        for point in oriented_matchings(tuple(range(m)), (1,) * m):
            observed.add(point)
            visits += 1
        expected = {ts for ts in product(range(3), repeat=m) if sum(ts) == m}
        require(observed == expected, "matching/prefix object identity", m=m)
        matching_visits += visits
        require(matching_visits <= 100000, "matching cap")
        emit(out, "matching_complete", m=m, matchings=visits, unique_legal_vertices=len(observed))
    patterns = targets = candidates = vertex_dots = target_dots = accepted = corrections = odd_gaps = 0
    reasons: dict[str, int] = {}
    for m in (3, 4):
        for ratios in product((2, 4), repeat=m):
            vertices = actual_image_vertices(ratios)
            facets, number, dots = image_facets(vertices)
            candidates += number
            vertex_dots += dots
            aa, bb = (F(1),) * m, tuple(F(r, 3) for r in ratios)
            grid = [tuple((F(-r), F(-r, 2), F(0), F(3, 2), F(3))) for r in ratios]
            samples = list(product(*grid))
            samples.append((F(0),) * m)
            plus = [j for j, r in enumerate(ratios) if r == 2]
            odd_sample = None
            if len(plus) % 2 and len(plus) < m:
                odd_sample = tuple(F(3 - r, 2) if r == 2 else F(0) for r in ratios)
                samples.append(odd_sample)
            local_accept = local_corrections = 0
            for scaled in samples:
                dd = tuple(x / 3 for x in scaled)
                answer = innovation_image_test(aa, bb, dd)
                truth = True
                for normal, bound in facets:
                    target_dots += 1
                    if sum(F(c) * x for c, x in zip(normal, scaled)) > bound:
                        truth = False
                        break
                require(answer.feasible == truth, "closed criterion versus actual image facets",
                        m=m, ratios=ratios, target=scaled, criterion=answer, facet_truth=truth)
                verify_certificate(answer, aa, bb, dd)
                if answer.feasible:
                    accepted += 1
                    local_accept += 1
                reasons[answer.reason] = reasons.get(answer.reason, 0) + 1
                if answer.minimum is not None:
                    for extreme in (answer.minimum, answer.maximum):
                        if extreme is not None and extreme.repair:
                            corrections += 1
                            local_corrections += 1
                if odd_sample is not None and scaled == odd_sample:
                    require(not answer.feasible and answer.maximum is not None and
                            answer.target_balance - answer.maximum.value == F(1, 7),
                            "exact growing odd-exchange gap", ratios=ratios)
                    odd_gaps += 1
                targets += 1
                require(targets <= 12000, "target cap")
            patterns += 1
            require(patterns <= 24 and candidates <= 65000 and vertex_dots <= 1500000,
                    "facet audit caps")
            emit(out, "coefficient_pattern_complete", m=m, ratios=ratios,
                 legal_vertices=len(vertices), exact_facets=len(facets),
                 targets=len(samples), accepted=local_accept,
                 repaired_extrema=local_corrections, facet_candidates=number,
                 elapsed=time.monotonic() - start)
    emit(out, "bounded_image_complete", patterns=patterns, targets=targets,
         accepted=accepted, reasons=reasons, repaired_extrema=corrections,
         odd_exchange_gaps=odd_gaps, matching_visits=matching_visits,
         facet_candidates=candidates, vertex_facet_dot_checks=vertex_dots,
         target_facet_dot_checks=target_dots, discrepancies=0,
         full_R1_integer_root_witnesses=0, elapsed=time.monotonic() - start)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("a", encoding="utf-8") as out:
        emit(out, "bounded_image_start", python=sys.version, platform=platform.platform(),
             source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        try:
            audit(out)
        except Exception as exc:
            emit(out, "bounded_image_failed", error_type=type(exc).__name__, detail=str(exc))
            raise


if __name__ == "__main__":
    main()
