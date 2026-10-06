"""Exact bounded controls for OTTER12-MR; see ../run.md before execution."""
from __future__ import annotations

import itertools
import json
from fractions import Fraction
from math import gcd
from pathlib import Path


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def cycle_count(p: tuple[int, ...]) -> int:
    seen: set[int] = set()
    count = 0
    for start in range(len(p)):
        if start in seen:
            continue
        count += 1
        i = start
        while i not in seen:
            seen.add(i)
            i = p[i]
    return count


def connected(g: int, edges: list[tuple[int, int]]) -> bool:
    reached = {0}
    changed = True
    while changed:
        changed = False
        for a, b in edges:
            a %= g
            b %= g
            if (a in reached) != (b in reached):
                reached.update((a, b))
                changed = True
    return len(reached) == g


def valuation2(n: int) -> int:
    require(n > 0, "valuation domain")
    return (n & -n).bit_length() - 1


def successor(x: int) -> int:
    y = 3 * x + 1
    return y >> valuation2(y)


def height(x: Fraction | int, m: Fraction | int) -> int:
    h = 0
    while x >= m * (1 << (h + 1)):
        h += 1
    return h


def permutation_controls() -> dict:
    cases = one_cycle = chord_cases = 0
    insufficient = None
    crossing_example = None
    for u in range(2, 9):
        for sigma in itertools.permutations(range(u)):
            inversions = [
                (i, j) for i in range(u) for j in range(i + 1, u)
                if sigma[i] > sigma[j]
            ]
            for z in range(1, u):
                cases += 1
                g = gcd(u, z)
                pi = tuple((v + z) % u for v in sigma)
                c = cycle_count(pi)
                passes = (
                    len(inversions) >= g - 1
                    and (len(inversions) - g + 1) % 2 == 0
                    and connected(g, inversions)
                )
                if c == 1:
                    one_cycle += 1
                    require(passes, f"necessary signature failed: {u,z,sigma}")
                elif passes and sigma != tuple(range(u)) and insufficient is None:
                    insufficient = {
                        "u": u, "z": z, "sigma": sigma,
                        "inversions": inversions, "pi": pi, "cycles": c,
                    }
        for a in range(u - 1):
            for b in range(a + 2, u - 1):
                sigma_list = list(range(u))
                sigma_list[a], sigma_list[a + 1] = a + 1, a
                sigma_list[b], sigma_list[b + 1] = b + 1, b
                for z in range(1, u):
                    if gcd(u, z) != 1:
                        continue
                    chord_cases += 1
                    q = pow(z, -1, u)
                    r = ((b - a) * q) % u
                    s = (r + q) % u
                    crosses = (0 < r < q) != (0 < s < q)
                    pi = tuple((v + z) % u for v in sigma_list)
                    c = cycle_count(pi)
                    require((c == 1) == crosses, "two-chord test failed")
                    require(c in (1, 3), "two swaps gave unexpected cycle count")
                    if crosses and crossing_example is None:
                        crossing_example = {
                            "u": u, "z": z, "pairs": [[a, a + 1], [b, b + 1]],
                            "rotation_inverse": q, "pi": pi,
                        }
    return {
        "cases": cases, "single_cycle_cases": one_cycle,
        "two_chord_cases": chord_cases,
        "necessary_signature_not_sufficient": insufficient,
        "two_chord_crossing_single_cycle": crossing_example,
    }


def arithmetic_pair_controls() -> dict:
    cases = inversions = ties = 0
    smallest = None
    for m in range(1, 32, 2):
        for x0, y0 in itertools.combinations(range(m, 256, 2), 2):
            cases += 1
            hx0, hy0 = height(x0, m), height(y0, m)
            if x0 * (1 << hy0) < y0 * (1 << hx0):
                x, y, hx, hy = x0, y0, hx0, hy0
            else:
                x, y, hx, hy = y0, x0, hy0, hx0
            diff = (3 * y + 1) * (1 << hx) - (3 * x + 1) * (1 << hy)
            d = hy - hx
            predicted = False
            delta = None
            if d > 0:
                delta = y - (1 << d) * x
                require(delta > 0 and delta % 2 == 1, "bad normalized gap")
                predicted = 3 * delta < (1 << d) - 1
            require((diff < 0) == predicted, "inversion criterion failed")
            if diff == 0:
                ties += 1
                require(successor(x) == successor(y), "tie lacks equal successor")
            if diff < 0:
                inversions += 1
                require(d >= 3, "integer inversion below height three")
                require(valuation2(3 * y + 1) == valuation2(3 * delta + 1) < d,
                        "valuation localization failed")
                if smallest is None:
                    smallest = {"m": m, "x": x, "y": y, "d": d, "delta": delta}
                if d == 3:
                    require(delta == 1, "height-three inversion gap")
                    require(successor(y) == 6 * x + 1, "first forced successor")
                    require(successor(successor(y)) == 9 * x + 2,
                            "second forced successor")
    return {"cases": cases, "inversions": inversions, "ties": ties,
            "first_inversion": smallest}


def rational_profile(word: tuple[int, ...]) -> list[Fraction] | None:
    rho = 0
    e_sum = 0
    for e in word:
        rho = 3 * rho + (1 << e_sum)
        e_sum += e
    d = (1 << e_sum) - 3 ** len(word)
    if d <= 0:
        return None
    x = Fraction(rho, d)
    states = [x]
    for e in word:
        x = (3 * x + 1) / (1 << e)
        states.append(x)
    require(states[-1] == states[0], "rational closure formula")
    return states[:-1]


def describe_profile(word: tuple[int, ...], states: list[Fraction]) -> dict:
    m = min(states)
    hs = [height(x, m) for x in states]
    mantissae = [x / (1 << h) for x, h in zip(states, hs)]
    order = sorted(range(len(word)), key=mantissae.__getitem__)
    rank = {t: i for i, t in enumerate(order)}
    aa = [(3 * states[t] + 1) / (1 << hs[t]) for t in order]
    a_order = sorted(range(len(word)), key=aa.__getitem__)
    sigma = [0] * len(word)
    for j, i in enumerate(a_order):
        sigma[i] = j
    pi = [rank[(t + 1) % len(word)] for t in order]
    z = sum(word) - len(word)
    inv = sum(sigma[i] > sigma[j] for i in range(len(word))
              for j in range(i + 1, len(word)))
    return {
        "exponents": word, "u": len(word), "n": sum(word),
        "states": [str(x) for x in states],
        "minimum": str(m), "maximum": str(max(states)),
        "determinant": (1 << sum(word)) - 3 ** len(word),
        "common_reduced_denominator": states[0].denominator,
        "height_profile": hs, "mantissa_order_phases": order,
        "sigma": sigma, "pi": pi, "inversions": inv,
        "rotation_factorization": pi == [(v + z) % len(word) for v in sigma],
        "integer_span_bound": min(aa) > 3 * m and max(aa) < 6 * m,
    }


def rational_controls() -> dict:
    words = necklaces = positive = above_one = nonintegral_zero_defect = 0
    best = None
    best_minimum = Fraction(0)
    for u in range(1, 13):
        for word in itertools.product((1, 2), repeat=u):
            words += 1
            if any(word[k:] + word[:k] <= word for k in range(1, u)):
                continue
            necklaces += 1
            states = rational_profile(word)
            if states is None:
                continue
            positive += 1
            require(len(set(states)) == u, "primitive word has repeated state")
            if min(states) <= 1:
                continue
            above_one += 1
            require(all(x.numerator % 2 and x.denominator % 2 for x in states),
                    "rational oddness")
            data = describe_profile(word, states)
            if (data["inversions"] == 0 and data["rotation_factorization"]
                    and data["integer_span_bound"] and states[0].denominator > 1):
                nonintegral_zero_defect += 1
                if min(states) > best_minimum:
                    best_minimum = min(states)
                    best = data
    return {
        "raw_words": words, "primitive_necklaces": necklaces,
        "positive": positive, "minimum_above_one": above_one,
        "nonintegral_zero_defect_controls": nonintegral_zero_defect,
        "largest_minimum_zero_defect_control_in_domain": best,
    }


def static_control() -> dict:
    states = [11, 17, 19, 89, 137]
    m = min(states)
    states.sort(key=lambda x: Fraction(x, 1 << height(x, m)))
    aa = [Fraction(3 * x + 1, 1 << height(x, m)) for x in states]
    sigma = [sorted(aa).index(a) for a in aa]
    z = sum(a >= 4 * m for a in aa)
    pi = [(v + z) % len(states) for v in sigma]
    return {
        "states_in_mantissa_order": states,
        "sigma": sigma, "normalized_high_count": z,
        "ordinal_permutation": pi, "ordinal_cycle_count": cycle_count(tuple(pi)),
        "actual_successors": [successor(x) for x in states],
        "successor_set_closed": set(map(successor, states)) == set(states),
        "omitted_predicate": "exact equality of successor state set with input state set",
    }


def main() -> None:
    result = {
        "scope": "bounded exact controls; not a search for integral Collatz cycles",
        "permutations": permutation_controls(),
        "arithmetic_pairs": arithmetic_pair_controls(),
        "rational_cycles": rational_controls(),
        "static_integer_control": static_control(),
        "failures": 0,
    }
    path = Path(__file__).resolve().parents[1] / "results" / "order-controls.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
