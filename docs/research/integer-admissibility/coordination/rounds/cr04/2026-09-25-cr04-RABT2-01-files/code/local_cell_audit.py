#!/usr/bin/env python3
"""Bounded exact author audit for CR04 RABT2/01-02. No cyclic R1 search."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import platform
import sys
import time
from fractions import Fraction as F
from pathlib import Path


def require(condition: bool, label: str, **context: object) -> None:
    if not condition:
        raise AssertionError(json.dumps({"predicate": label, **context}, default=str))


def odd_unit(x: int | F) -> bool:
    x = F(x)
    return x.denominator == 1 and x > 0 and x.numerator % 2 == 1 and x.numerator % 3 != 0


def possible_y(lo: F, hi: F, unit: bool = True) -> list[int]:
    return [y for y in range(max(1, math.ceil(lo)), math.floor(hi) + 1)
            if y % 2 and (not unit or y % 3)]


def audit_c1() -> dict:
    systems = feasible = nonunit = 0
    endpoints = {"1": 0, "2": 0}
    nonunit_example = None
    for x in range(1, 20002, 2):
        if x % 3 == 0:
            continue
        for c, d in itertools.product((2, 4), repeat=2):
            systems += 1
            w = F(3 * x + 1, c)
            for y in possible_y((1 + 3 * w) / (2 * d), (2 + 3 * w) / (2 * d), False):
                sigma = 2 * d * y - 3 * w
                if y % 3:
                    feasible += 1
                    require(sigma in (1, 2), "C1 source extreme", x=x, y=y, c=c, d=d, sigma=sigma)
                    hidden = w if sigma == 1 else w / 2
                    require(odd_unit(hidden), "C1 actual hidden odd unit", hidden=hidden, x=x, y=y)
                    endpoints[str(sigma)] += 1
                elif sigma not in (1, 2):
                    nonunit += 1
                    require(sigma == F(3, 2), "C1 nonunit failure mode", sigma=sigma)
                    if nonunit_example is None:
                        nonunit_example = dict(x=x, y=y, c=c, d=d, w=str(w), sigma=str(sigma))
    require(nonunit > 0, "nonunit boundary control nonvacuity")
    return dict(systems=systems, unit_feasible=feasible, endpoints=endpoints,
                nonunit_fractional_cases=nonunit, first_nonunit_counterexample=nonunit_example)


def core_candidates(c0: int, c: int, e: int) -> list[tuple[int, int, F]]:
    result = []
    for x in range(1, 258, 2):
        if x % 3 == 0:
            continue
        p = F(3 * x + 1, c0)
        for y in possible_y((9 * p + 3 + c) / (2 * c * e),
                            (9 * p + 6 + 2 * c) / (2 * c * e)):
            result.append((x, y, p))
    return result


def audit_c3() -> dict:
    cache = {(c0, c, e): core_candidates(c0, c, e)
             for c0, c, e in itertools.product((2, 4), repeat=3)}
    tested = feasible = half_port_candidates = 0
    patterns = {}
    for ca, cb in ((2, 4), (4, 2)):
        for c0a, ea, c0b, eb in itertools.product((2, 4), repeat=4):
            for (xa, ya, pa), (xb, yb, pb) in itertools.product(cache[c0a, ca, ea], cache[c0b, cb, eb]):
                tested += 1
                half_port_candidates += pa.denominator == 2 or pb.denominator == 2
                r1, r2 = 3 + 3 * pa - 2 * eb * yb, 3 + 3 * pb - 2 * ea * ya
                det = ca * cb - 9
                u, v = (cb * r1 + 3 * r2) / det, (3 * r1 + ca * r2) / det
                a = (ca * u - 3 * pa, 2 * ea * ya - 3 * u)
                b = (cb * v - 3 * pb, 2 * eb * yb - 3 * v)
                require(a[0] + b[1] == 3 and a[1] + b[0] == 3,
                        "C3 complementary identities", a=a, b=b)
                if not (1 <= a[0] <= a[1] <= 2 and 1 <= b[0] <= b[1] <= 2):
                    continue
                feasible += 1
                require(all(s in (1, 2) for s in a + b), "C3 collapse", a=a, b=b,
                        xa=xa, xb=xb, ya=ya, yb=yb, ca=ca, cb=cb)
                require(all(w.denominator == 1 for w in (pa, pb, u, v)),
                        "C3 cleared entrance and internal states", pa=pa, pb=pb, u=u, v=v)
                key = ";".join(",".join(map(str, pair)) for pair in (a, b))
                patterns[key] = patterns.get(key, 0) + 1
    require(feasible > 0 and half_port_candidates > 0, "C3 panel nonvacuity")
    return dict(single_core_candidates={str(k): len(v) for k, v in cache.items()},
                paired_candidates=tested, candidates_with_half_integral_entrance=half_port_candidates,
                hull_feasible=feasible, feasible_fractional=0, deterministic_patterns=patterns)


def propagate(x: int, coefficients: tuple[int, ...], sigma: tuple[F, ...]) -> list[F]:
    w = F(3 * x + 1, coefficients[0])
    states = [w]
    for c, s in zip(coefficients[1:], sigma, strict=True):
        w = (3 * w + s) / c
        states.append(w)
    return states


def certificate(name: str, height: int, coefficients: tuple[int, ...],
                outside: tuple[tuple[int, int], tuple[int, int]],
                profiles: list[tuple[tuple[int, ...], tuple[int, ...]]],
                weights: tuple[F, ...], expected: tuple[tuple[F, ...], tuple[F, ...]]) -> dict:
    require(sum(weights) == 1 and all(w > 0 for w in weights), "certificate weights", name=name)
    require(all(odd_unit(t) for pair in outside for t in pair), "outside odd units", name=name)
    inventories = [sorted(h for side in profile for h in side) for profile in profiles]
    require(all(inv == inventories[0] for inv in inventories), "same profile histogram", name=name)
    for profile in profiles:
        for side in profile:
            require(list(side) == sorted(side, reverse=True), "nonincreasing local profile", name=name)
    all_states = []
    for side, (x, y) in enumerate(outside):
        sigma = tuple(sum(w * 2 ** (height - profile[side][j])
                          for profile, w in zip(profiles, weights, strict=True))
                      for j in range(len(coefficients) - 1))
        require(sigma == expected[side], "certificate mean", name=name, sigma=sigma)
        states = propagate(x, coefficients, sigma)
        require(states[-1] == 2 ** height * y, "common recurrence endpoint", name=name, states=states, y=y)
        all_states.append(list(map(str, states)))
    require(any(s not in tuple(2 ** j for j in range(height + 1)) for side in expected for s in side),
            "source mean not a pure profile value", name=name)
    # Test every local monotone profile pair with the same complete combined histogram.
    choices = list(itertools.combinations_with_replacement(range(height + 1), len(coefficients) - 1))
    choices = [tuple(reversed(c)) for c in choices]
    tested = 0
    for a, b in itertools.product(choices, repeat=2):
        if sorted(a + b) != inventories[0]:
            continue
        tested += 1
        endpoints = [propagate(outside[k][0], coefficients, tuple(F(2 ** (height - h)) for h in side))[-1]
                     for k, side in enumerate((a, b))]
        require(any(endpoints[k] != 2 ** height * outside[k][1] for k in (0, 1)),
                "no deterministic pair at supplied outside states", name=name, profile=(a, b))
    return dict(name=name, max_height=height, coefficients=coefficients, outside=outside,
                profiles=profiles, weights=list(map(str, weights)), histogram= inventories[0],
                normalized_sources=[[str(s) for s in side] for side in expected],
                normalized_states=all_states, deterministic_pairs_rejected=tested,
                full_cyclic_R1_witness=False)


def audit_certificates() -> list[dict]:
    t2 = [((1, 1), (0, 0)), ((0, 0), (1, 1))]
    t1 = [((1, 0), (0, 0)), ((0, 0), (1, 0))]
    return [
        certificate("span_two_one_cell", 2, (4, 2), ((59, 17), (187, 53)),
                    [((2,), (0,)), ((0,), (2,))], (F(1, 2), F(1, 2)), ((F(5, 2),), (F(5, 2),))),
        certificate("matching_C2_determinant_five", 1, (4, 2, 4), ((53, 23), (257, 109)),
                    t2, (F(2, 5), F(3, 5)), ((F(8, 5), F(8, 5)), (F(7, 5), F(7, 5)))),
        certificate("matching_C4_determinant_seven", 1, (2, 4, 2), ((121, 103), (19, 17)),
                    t2, (F(4, 7), F(3, 7)), ((F(10, 7), F(10, 7)), (F(11, 7), F(11, 7)))),
        certificate("residual_count_one_hidden_nonunit", 1, (4, 2, 4), ((143, 61), (271, 115)),
                    t1, (F(1, 2), F(1, 2)), ((F(3, 2), F(2)), (F(3, 2), F(2)))),
    ]


def audit_mechanical() -> dict:
    patterns = ("10", "101", "010")
    counts = dict.fromkeys(patterns, 0)
    first = {}
    rows = positions = 0
    for u in range(3, 98):
        for n in range(u + 1, 2 * u):
            if math.gcd(n, u) != 1 or 2 ** n - 3 ** u <= 1:
                continue
            rows += 1
            a = "".join(str(((t + 1) * n) // u - (t * n) // u - 1) for t in range(u))
            for t in range(u):
                positions += 1
                for p in patterns:
                    word = "".join(a[(t + j) % u] for j in range(len(p)))
                    if word == p:
                        counts[p] += 1
                        first.setdefault(p, dict(n=n, u=u, start=t, word=p))
    require(all(counts.values()), "all required coefficient patterns have core-row embeddings")
    return dict(core_rows=rows, cyclic_positions=positions, occurrence_counts=counts,
                first_occurrence=first, scope="mechanical factors only; no global admission")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    result = {"status": "running", "python": sys.version, "platform": platform.platform(),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "phases": {}, "independent_review": False, "full_cyclic_R1_search": False}

    def save() -> None:
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True, default=str) + "\n")

    try:
        for name, fn in (("C1", audit_c1), ("C3", audit_c3),
                         ("C4", audit_certificates), ("mechanical", audit_mechanical)):
            result["phases"][name] = fn()
            save()
        result["status"] = "passed"
    except Exception as exc:
        result["status"] = "failed"
        result["error"] = repr(exc)
        raise
    finally:
        result["wall_seconds"] = time.monotonic() - started
        save()
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
