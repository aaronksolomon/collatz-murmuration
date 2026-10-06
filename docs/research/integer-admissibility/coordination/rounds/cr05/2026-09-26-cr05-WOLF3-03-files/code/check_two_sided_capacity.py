#!/usr/bin/env python3
"""Exact bounded TS1--TS4 interface audit; domains are declared in ../run.md."""
from __future__ import annotations

from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import hashlib
import json
import sys
import time

START = time.monotonic()
COUNTS: Counter[str] = Counter()
SECTIONS: dict[str, dict[str, int]] = {}
PREDICATES = 0


def require(condition: bool, name: str) -> None:
    global PREDICATES
    PREDICATES += 1
    if not condition:
        raise AssertionError(name)
    if PREDICATES % 4096 == 0:
        if PREDICATES >= 10_000_000 or time.monotonic() - START > 27:
            raise RuntimeError("declared counter/deadline reached")


def checkpoint(section: str, before: Counter[str]) -> None:
    delta = dict(COUNTS - before)
    SECTIONS[section] = delta
    print(json.dumps({"section": section, "counts": delta,
                      "predicates": PREDICATES}, sort_keys=True),
          file=sys.stderr, flush=True)


def affine(word: tuple[int, ...]) -> tuple[int, int]:
    exponent = numerator = 0
    for e in word:
        numerator = 3 * numerator + (1 << exponent)
        exponent += e
    return exponent, numerator


def arithmetic() -> None:
    before = COUNTS.copy()
    for length in range(1, 6):
        for word in product(range(1, 5), repeat=length):
            total, numerator = affine(word)
            modulus = 1 << (total + 1)
            entrance = (((1 << total) - numerator)
                        * pow(3 ** length, -1, modulus)) % modulus
            trajectories = []
            for shift in range(3):
                x = entrance + shift * modulus
                require(x > 0 and x % 2 == 1, "positive odd entrance")
                trajectory = [x]
                for e in word:
                    a = 3 * x + 1
                    require(a % (1 << e) == 0, "integral local quotient")
                    x = a >> e
                    require(x > 0 and x % 2 == 1, "exact valuation")
                    trajectory.append(x)
                    COUNTS["valuation_steps"] += 1
                trajectories.append(trajectory)
                COUNTS["entrance_representatives"] += 1
            for past in range(length + 1):
                em, cm = affine(word[:past])
                ep, cp = affine(word[past:])
                future = length - past
                common_modulus = 3 ** past * (1 << ep)
                centers = [path[past] for path in trajectories]
                for path, center in zip(trajectories, centers):
                    require((1 << em) * center == 3 ** past * path[0] + cm,
                            "past identity")
                    require((1 << ep) * path[-1] == 3 ** future * center + cp,
                            "future identity")
                    if past:
                        require(center % (3 ** past) ==
                                (cm * pow(1 << em, -1, 3 ** past)) % (3 ** past),
                                "incoming ternary class")
                    if ep:
                        require(center % (1 << ep) ==
                                (-cp * pow(3 ** future, -1, 1 << ep)) % (1 << ep),
                                "outgoing dyadic class")
                for left, right in ((0, 1), (0, 2), (1, 2)):
                    difference = centers[right] - centers[left]
                    require(difference > 0 and difference % common_modulus == 0,
                            "same-center product divisor")
                    COUNTS["center_pairs"] += 1
                COUNTS["central_splits"] += 1
            COUNTS["exponent_words"] += 1
    checkpoint("arithmetic", before)


def components(spacing: tuple[int, ...], bases: tuple[int, ...]):
    count = len(spacing)
    positions = [0]
    for d in spacing:
        positions.append(positions[-1] + d)
    u = positions[-1]
    good = [d <= 5 and bases[j] == bases[(j + 1) % count]
            for j, d in enumerate(spacing)]
    bad = [j for j in range(count) if not good[j]]
    chains = []
    if bad:
        for j in bad:
            first = (j + 1) % count
            if not good[first]:
                continue
            edges = []
            cursor = first
            while good[cursor]:
                edges.append(cursor)
                cursor = (cursor + 1) % count
            nodes = [positions[first]]
            for edge in edges:
                nodes.append(nodes[-1] + spacing[edge])
            chains.append((bases[first], edges, nodes))
    return u, positions[:-1], good, bad, chains


def arrangement_case(spacing: tuple[int, ...], bases: tuple[int, ...],
                     q: int, h: int) -> tuple[int, int]:
    u, positions, good, bad, chains = components(spacing, bases)
    require(1 <= q and q + 8 < u, "arrangement horizon")
    selected: set[int] = set()
    loads: Counter[int] = Counter()
    covered_rapid = 0
    forward = 0
    expected = 0

    def audit_cover(center: int, left: int, nodes: list[int],
                    edges: list[int]) -> None:
        nonlocal covered_rapid
        require(left <= center <= left + q, "center in window")
        require(nodes[0] <= left and left + q <= nodes[-1], "fixed containment")
        a = bisect_right(nodes, left) - 1
        b = bisect_left(nodes, left + q)
        offset = left - nodes[a]
        duration = nodes[b] - nodes[a]
        require(0 <= offset <= 4, "initial offset")
        require(q <= duration <= q + 8, "whole-cover overhead")
        require(0 <= center - left <= q, "stored split")
        edge_list = edges[a:b]
        require(len(edge_list) == len(set(edge_list)), "no repeated cyclic link")
        outside = sum(not (left <= nodes[k] and nodes[k + 1] <= left + q)
                      for k in range(a, b))
        require(outside <= 2, "only two boundary links")
        for j in edge_list:
            if spacing[j] == 2:
                loads[j] += 1
                covered_rapid += 1
        require(center % u not in selected, "unique original center")
        selected.add(center % u)
        COUNTS["selected_windows"] += 1

    if not bad:
        if bases[0] <= h:
            expected = len(spacing)
            forward = expected
            for j, center in enumerate(positions):
                nodes = [center]
                edges = []
                cursor = j
                while nodes[-1] < center + q:
                    edges.append(cursor)
                    nodes.append(nodes[-1] + spacing[cursor])
                    cursor = (cursor + 1) % len(spacing)
                audit_cover(center, center, nodes, edges)
    else:
        for base, edges, nodes in chains:
            duration = nodes[-1] - nodes[0]
            if base > h or duration < q:
                continue
            expected += len(nodes)
            for center in nodes:
                left = max(nodes[0], min(center - q // 2, nodes[-1] - q))
                audit_cover(center, left, nodes, edges)
                forward += center + q <= nodes[-1]
    require(len(selected) == expected, "exact component population")
    require(sum(loads.values()) == covered_rapid, "incidence equality")
    require(all(mu <= q + 5 for mu in loads.values()), "rapid-link load bound")
    require(len(selected) >= forward, "two-sided includes forward population")
    COUNTS["rapid_cover_incidences"] += covered_rapid
    if all(base == 0 for base in bases) and bad:
        deficit = (len(bad) - len(chains)
                   + sum(len(nodes) for _, _, nodes in chains
                         if nodes[-1] - nodes[0] < q))
        require(len(spacing) - len(selected) == deficit, "TS4 spectrum identity")
        COUNTS["spectrum_identities"] += 1
    COUNTS["arrangement_scale_cutoffs"] += 1
    return len(selected), forward


def arrangement() -> list[dict[str, int]]:
    before = COUNTS.copy()
    for length in range(1, 6):
        for spacing in product(range(2, 8), repeat=length):
            zero = (0,) * length
            base_words = [zero]
            if length <= 3:
                base_words.extend(b for b in product((0, 1), repeat=length) if b != zero)
            for bases in base_words:
                u = sum(spacing)
                for q in range(1, min(16, u - 9) + 1):
                    for h in (0, 1):
                        arrangement_case(spacing, bases, q, h)
                COUNTS["spacing_base_objects"] += 1
    controls = []
    for k in range(1, 21):
        spacing = (4,) * k + (6, 6)
        q = 4 * k
        centers, forward = arrangement_case(spacing, (0,) * len(spacing), q, 0)
        require(centers == k + 1 and forward == 1, "boundary-coverage control")
        controls.append({"k": k, "q": q, "u": sum(spacing),
                         "two_sided": centers, "forward_only": forward})
    COUNTS["boundary_controls"] = len(controls)
    checkpoint("arrangement", before)
    return controls


def mechanical() -> None:
    before = COUNTS.copy()
    for u in range(3, 25):
        for z in range(1, u):
            n = u + z
            if gcd(u, z) != 1 or (1 << n) - 3 ** u <= 1:
                continue
            COUNTS["core_rows"] += 1
            for q in range(1, min(5, u - 9) + 1):
                contexts = set()
                low = q * n // u
                high = (q * n + u - 1) // u
                for start in range(u):
                    increments = tuple(((start + i + 1) * n // u
                                        - (start + i) * n // u - 1)
                                       for i in range(q))
                    contexts.add(increments)
                    total = (start + q) * n // u - start * n // u
                    require(low <= total <= high, "cyclic mechanical balance")
                    COUNTS["mechanical_windows"] += 1
                    if start + q >= u:
                        COUNTS["mechanical_seam_windows"] += 1
                    for heights in product((0, 1), repeat=q + 1):
                        if any(heights[i + 1] > heights[i] + increments[i]
                               for i in range(q)):
                            continue
                        exponents = tuple(1 + increments[i] + heights[i] - heights[i + 1]
                                          for i in range(q))
                        for past in range(q + 1):
                            if heights[past] != 0:
                                continue
                            future_sum = sum(exponents[past:])
                            require(4 * 3 ** past * (1 << future_sum) > 3 ** q,
                                    "split-uniform modulus floor")
                            COUNTS["legal_slab_splits"] += 1
                require(len(contexts) <= q + 1, "mechanical context bound")
                COUNTS["mechanical_context_tests"] += 1
    checkpoint("mechanical_scale", before)


def code_mass() -> None:
    before = COUNTS.copy()
    r = Fraction(19, 11)
    weights = {e: r ** (-e) * (Fraction(1, 32) if e == 2 else 1)
               for e in range(2, 6)}
    pressure = sum((e - 1) * weights[e] for e in weights)
    require(pressure == Fraction(78901075, 79235168) and pressure < 1,
            "exact branching pressure")
    mass = {j: Fraction(1) for j in range(-4, 1)}
    for target in range(1, 45):
        mass[target] = sum((e - 1) * weights[e] * mass[target - e]
                           for e in weights)
        require(mass[target] <= 1, "first-passage mass")
        COUNTS["mass_recurrence_targets"] += 1

    def leaves(remaining: int, duration: int, weight: Fraction,
               target: int):
        if remaining <= 0:
            require(target <= duration <= target + 4, "leaf overhang")
            COUNTS["decorated_leaves"] += 1
            return weight
        result = Fraction(0)
        for e in range(2, 6):
            for _fall in range(1, e):
                result += leaves(remaining - e, duration + e, weight * weights[e], target)
        return result

    for target in range(1, 13):
        total = leaves(target, 0, Fraction(1), target)
        require(total == mass[target], "enumerated/recursive leaf mass")
        COUNTS["enumerated_mass_targets"] += 1
    for q in range(1, 41):
        normalized = sum(mass[q + a] for a in range(5)) / 5
        require(normalized <= 1, "offset/split/context mass normalization")
        COUNTS["normalized_code_targets"] += 1
    checkpoint("code_mass", before)


def main() -> None:
    status = "PASS"
    error = None
    controls = []
    try:
        arithmetic()
        controls = arrangement()
        mechanical()
        code_mass()
    except Exception as exc:
        status = "FAIL"
        error = repr(exc)
    payload = {
        "status": status,
        "scope": "bounded TS1--TS4 interfaces, not R1 admission or independent semantic review",
        "python": sys.version.split()[0],
        "elapsed_seconds": round(time.monotonic() - START, 6),
        "predicates": PREDICATES,
        "counts": dict(COUNTS),
        "sections": SECTIONS,
        "boundary_controls": controls,
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "error": error,
    }
    print(json.dumps(payload, indent=2, sort_keys=True), flush=True)
    if status != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
