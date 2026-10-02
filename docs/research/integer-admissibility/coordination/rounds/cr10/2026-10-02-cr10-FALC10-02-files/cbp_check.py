#!/usr/bin/env python3
"""FALC10-CBP-1: preregistered exact controls, no external dependencies."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, comb, prod
from pathlib import Path
import hashlib
import json
import time
import traceback

DIVISOR_CAP = 60_000
OTHER_CAP = 5_000
ROWS = ((5, 3, 2), (7, 4, 3), (8, 5, 3), (11, 6, 5), (12, 7, 5))
ROOT = Path(__file__).resolve().parent
report: dict = {"run_id": "FALC10-CBP-1", "divisor_cap": DIVISOR_CAP,
                "other_cap": OTHER_CAP, "execution_count": 1,
                "omissions": ["2^71 basin", "full canonical-root/height priors",
                              "other R28 conditions", "missing seam equations"]}
other_count = 0
started = time.monotonic()


def tick_other() -> None:
    global other_count
    other_count += 1
    assert other_count <= OTHER_CAP, "other entrance candidate cap"


def affine(word: tuple[int, ...]) -> tuple[int, int, int, list[tuple[F, F]]]:
    """Return A,C,B and every affine state, including the outgoing endpoint."""
    A, C, B = 1, 0, 1
    points = [(F(1), F(0))]
    for gap in word:
        assert 0 <= gap <= 3
        A, C, B = 3 * A, 3 * C + B, B * 2 ** (gap + 1)
        points.append((F(A, B), F(C, B)))
    return A, C, B, points


def trace(start: int, word: tuple[int, ...]) -> list[int] | None:
    if start <= 0 or start % 2 == 0:
        return None
    values = [start]
    x = start
    for gap in word:
        n = 3 * x + 1
        a = (n & -n).bit_length() - 1
        if a != gap + 1:
            return None
        x = n >> a
        values.append(x)
    return values


def progression(word: tuple[int, ...], k: int, residue: int) -> tuple[int, int]:
    A, C, B, _ = affine(word)
    binary_modulus = 2 * B
    b = ((B - C) * pow(A, -1, binary_modulus)) % binary_modulus
    m3 = 3 ** k
    assert gcd(residue, m3) == 1
    c = b + binary_modulus * (((residue - b) * pow(binary_modulus, -1, m3)) % m3)
    M = binary_modulus * m3
    assert 0 < c < M and c % 2 == 1
    return c, M


def incoming(gap: int) -> int:
    return pow(2, -(gap + 1), 3)


def factor(n: int) -> Counter:
    assert n > 0
    ans: Counter = Counter()
    p = 2
    while p * p <= n:
        while n % p == 0:
            ans[p] += 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        ans[n] += 1
    return ans


def divisors_of_product(n: int, c1: int, c2: int) -> list[int]:
    fs = factor(c1) + factor(c2)
    fs[2] += n
    values = [1]
    for p, power in sorted(fs.items()):
        values = [v * p ** j for v in values for j in range(power + 1)]
    return sorted(values)


def compositions(length: int, weight: int, prefix: tuple[int, ...] = ()):
    if length == 0:
        if weight == 0:
            yield prefix
        return
    for h in range(4):
        remaining = weight - h
        if 0 <= remaining <= 3 * (length - 1):
            yield from compositions(length - 1, remaining, prefix + (h,))


def check_crt() -> None:
    tests = 0
    for d in range(1, 5):
        for word in product(range(3), repeat=d):
            for k in (1, 2):
                for r in range(3 ** k):
                    if gcd(r, 3) != 1:
                        continue
                    c, M = progression(word, k, r)
                    for start in (c, c + M):
                        tick_other()
                        states = trace(start, word)
                        assert states is not None, (word, k, r, c, M, start)
                        assert start % (3 ** k) == r
                        _, _, _, ps = affine(word)
                        assert all(a * start + b == x for (a, b), x in zip(ps, states))
                        tests += 1
    assert tests == 1920
    report["F1"] = {"entrance_checks": tests, "status": "passed"}


def check_packing() -> None:
    words = ((0,), (1,), (0, 1), (1, 0), (0, 1, 1), (1, 0, 1), (0, 1, 1))
    pinned = trace(43, (0, 1))
    assert pinned == [43, 65, 49]
    occupied = set(pinned)
    sources = pinned[:-1].copy()
    images = pinned[1:].copy()
    gaps = [0, 1]
    previous_gap = 1
    baseline_sources: list[F] = []
    selected_sources: list[int] = []
    fixture: list[dict] = []
    error_numerator = F(0)
    pointwise_log_bound = F(0)
    for word in words:
        c, M = progression(word, 1, incoming(previous_gap))
        _, _, _, ps = affine(word)
        lower = max([F(999)] + [-b / a for a, b in ps])
        upper = min((F(10**12) - b) / a for a, b in ps)
        t = 1000
        q = len(ps)
        J = q * len(occupied) + comb(q, 2)
        delta = M * (J + 1)
        assert lower < t and t + delta < upper
        first = c + max(0, (t - c + M - 1) // M) * M
        chosen = None
        tries = 0
        for j in range(J + 1):
            tick_other()
            tries += 1
            start = first + j * M
            xs = trace(start, word)
            assert xs is not None
            assert all(0 < x < 10**12 for x in xs)
            if len(set(xs)) == q and occupied.isdisjoint(xs):
                chosen = xs
                break
        assert chosen is not None, (word, J)
        assert 0 <= chosen[0] - t < delta
        continuous = [a * t + b for a, b in ps[:-1]]
        for bval, actual in zip(continuous, chosen[:-1]):
            assert actual >= bval > 0
            pointwise_log_bound += (actual - bval) / (bval * (3 * actual + 1))
        baseline_sources.extend(continuous)
        selected_sources.extend(chosen[:-1])
        error_numerator += sum(a for a, _ in ps[:-1]) * delta
        fixture.append({"gaps": word, "residue": incoming(previous_gap), "c": c, "M": M,
                        "J": J, "tries": tries, "states": chosen,
                        "interval": [str(lower), str(upper)], "delta": delta})
        occupied.update(chosen)
        sources.extend(chosen[:-1])
        images.extend(chosen[1:])
        gaps.extend(word)
        previous_gap = word[-1]
    assert len(sources) == 17 and sum(gaps) == 10
    assert len(set(sources)) == len(sources)
    assert len(set(images)) == len(images)
    assert all(x % 3 == incoming(gaps[j - 1]) for j, x in enumerate(sources))
    A = min(baseline_sources)
    bound = error_numerator / (3 * A * A)
    assert 0 <= pointwise_log_bound <= bound
    baseline_product = prod(1 + F(1, 3 * x) for x in [F(43), F(65)] + baseline_sources)
    integer_product = prod(1 + F(1, 3 * x) for x in sources)
    assert baseline_product >= integer_product > 1
    Lambda = F(2**27, 3**17)
    successor_ratio = F(prod(images), prod(sources))
    assert integer_product == Lambda * successor_ratio
    report["F2_F3"] = {"status": "passed", "row": [27, 17, 10],
                        "marked_root": 43, "synthetic_windows": [0, 10**12],
                        "blocks": fixture, "sources": sources, "successors": images,
                        "A": str(A), "rational_error_bound": str(bound),
                        "rational_log_loss_upper_bound": str(pointwise_log_bound),
                        "baseline_product": str(baseline_product),
                        "integer_product": str(integer_product),
                        "row_Lambda": str(Lambda), "successor_product_ratio": str(successor_ratio),
                        "exact_product_attained": successor_ratio == 1,
                        "multiset_closed": Counter(sources) == Counter(images)}


def check_two_blocks() -> None:
    checks = 0
    words_done = 0
    maps_done = 0
    counts: Counter = Counter()
    nonclosed: list[dict] = []
    closed: list[dict] = []
    completed_rows: list[tuple[int, int, int]] = []
    location = None
    stop = "exhausted"
    finished = False
    for n, u, z in ROWS:
        assert u + z == n and 0 < z < u and gcd(u, z) == 1
        D = 2**n - 3**u
        assert D > 1
        for word in compositions(u, z):
            words_done += 1
            for cut in range(1, u // 2 + 1):
                maps_done += 1
                w1, w2 = word[:cut], word[cut:]
                A1, C1, B1, _ = affine(w1)
                A2, C2, B2, _ = affine(w2)
                assert B1 * B2 - A1 * A2 == D
                N = B1 * B2 * C1 * C2
                for q1 in divisors_of_product(n, C1, C2):
                    location = {"row": [n, u, z], "gaps": word, "cut": cut, "q1": q1}
                    if checks >= DIVISOR_CAP:
                        stop, finished = "divisor_cap", True
                        break
                    checks += 1
                    q2 = N // q1
                    assert q1 * q2 == N
                    if (q1 + A2 * C1) % D or (q2 + A1 * C2) % D:
                        counts["integer_congruence_fail"] += 1
                        continue
                    x, y = (q1 + A2 * C1) // D, (q2 + A1 * C2) // D
                    counts["integer_divisor_pairs"] += 1
                    assert x > 0 and y > 0
                    s, t = F(A1 * x + C1, B1), F(A2 * y + C2, B2)
                    assert s * t == x * y
                    assert F(C2 * (A1 * x + C1), D * x - A2 * C1) == y
                    xs, ys = trace(x, w1), trace(y, w2)
                    if xs is None or ys is None:
                        counts["actual_gap_fail"] += 1
                        continue
                    counts["actual_trace_pairs"] += 1
                    sources, images = xs[:-1] + ys[:-1], xs[1:] + ys[1:]
                    if any(v < 5 or v % 3 == 0 for v in sources):
                        counts["floor_or_three_free_fail"] += 1
                        continue
                    counts["positive_three_free_pairs"] += 1
                    if any(v % 3 != incoming(word[j - 1]) for j, v in enumerate(sources)):
                        counts["cyclic_incoming_fail"] += 1
                        continue
                    if len(set(sources)) != u:
                        counts["source_injectivity_fail"] += 1
                        continue
                    if len(set(images)) != u:
                        counts["successor_injectivity_fail"] += 1
                        continue
                    assert prod(sources) == prod(images)
                    counts["admitted_J2_controls"] += 1
                    delta = sum(images) - sum(sources)
                    rho = A2 * C1 + B1 * C2
                    assert F(delta) == -(s - x) * F(rho - D * x, D * x - A2 * C1)
                    assert F(y) - s == s * F(rho - D * x, D * x - A2 * C1)
                    is_closed = Counter(sources) == Counter(images)
                    assert delta != 0 or is_closed
                    rec = {"row": [n, u, z], "gaps": word, "cut": cut,
                           "affine_blocks": [[A1, C1, B1], [A2, C2, B2]],
                           "factor_pair": [q1, q2], "entrances": [x, y],
                           "paths": [xs, ys], "sources": sources, "successors": images,
                           "first_moment_defect": delta, "closed": is_closed,
                           "synthetic_strict_ceiling": max(sources) + 1}
                    (closed if is_closed else nonclosed).append(rec)
                    if len(nonclosed) == 3:
                        stop, finished = "three_nonclosed_controls", True
                        break
                if finished:
                    break
            if finished:
                break
        if finished:
            break
        completed_rows.append((n, u, z))
    report["F4_F5"] = {"divisor_checks": checks, "word_visits": words_done,
                        "block_map_visits": maps_done, "gates": dict(counts),
                        "stop": stop, "last_location": location,
                        "completed_rows": completed_rows,
                        "full_preregistered_panel_exhausted": stop == "exhausted",
                        "nonclosed_controls": nonclosed, "closed_controls": closed}


try:
    check_crt()
    check_packing()
    check_two_blocks()
    report["status"] = "passed"
except Exception:
    report["status"] = "failed_assertion_or_error"
    report["error"] = traceback.format_exc()
finally:
    report["other_entrance_checks"] = other_count
    report["elapsed_seconds"] = time.monotonic() - started
    report["code_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (ROOT / "cbp_report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
if report["status"] != "passed":
    raise SystemExit(1)
