#!/usr/bin/env python3
"""Bounded exact checks for CR05/HAWK2 AF5 and AF6.

See ../run.md for registration. Local integer trajectories are not periodic
R1 witnesses. Only the Python standard library is used.
"""
from __future__ import annotations

from fractions import Fraction
from hashlib import sha256
import json
from math import gcd
import sys
from time import perf_counter

MAX_ROWS = 4096
MAX_TRAJECTORIES = 100_000
MAX_STEPS = 3_000_000
MAX_BITS = 20_000
COUNTS = {"small_rows": 0, "local_trajectories": 0, "recurrence_steps": 0}


def emit(record: dict) -> None:
    print(json.dumps(record, sort_keys=True), flush=True)


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 requires a positive integer")
    return (n & -n).bit_length() - 1


def unit_odd(n: int | Fraction) -> bool:
    return n > 0 and n.denominator == 1 and int(n) % 2 == 1 and int(n) % 3 != 0


def bounded(*values: int) -> None:
    if any(abs(n).bit_length() > MAX_BITS for n in values):
        raise RuntimeError("Registered integer bit cap exceeded")


def step_counter(k: int = 1) -> None:
    COUNTS["recurrence_steps"] += k
    if COUNTS["recurrence_steps"] > MAX_STEPS:
        raise RuntimeError("Registered recurrence cap exceeded")


def small_row_audit() -> dict:
    digest = sha256()
    off_strip = 0
    maximum_b = 0
    for u in range(3, 65):
        for n in range(u + 1, 2 * u):
            D = 2**n - 3**u
            if D <= 1 or gcd(n, u) != 1:
                continue
            COUNTS["small_rows"] += 1
            if COUNTS["small_rows"] > MAX_ROWS:
                raise RuntimeError("Registered row cap exceeded")
            rho = sum(2 ** (t * n // u) * 3 ** (u - 1 - t) for t in range(u))
            lower_left = (6 * rho + D) ** u
            lower_right = 2**n * (2 * rho) ** u
            upper_left = 2**n * rho**u
            upper_right = (3 * rho + D) ** u
            bounded(lower_left, lower_right, upper_left, upper_right)
            assert lower_left < lower_right
            assert upper_left < upper_right
            b = 1
            while 2 ** (b + 1) * D < 6 * rho + D:
                b += 1
            if 3 * n >= 5 * u:
                off_strip += 1
                assert rho < 6 * D and b <= 5
                maximum_b = max(maximum_b, b)
            digest.update(f"{n},{u},{D},{rho},{b}\n".encode())
    assert 6912 > 6859
    assert 13 * 3**6 == 9477
    return {"type": "slope_bracket", "rows": COUNTS["small_rows"],
            "off_strip_rows": off_strip, "off_strip_maximum_b": maximum_b,
            "exact_row_stream_sha256": digest.hexdigest(),
            "finite_constant": 9477, "unbounded_claim_proved_by_run": False}


def local_trajectory(n: int, u: int, p: int, d: int, K: int) -> dict:
    def a(t: int) -> int:
        return (t + 1) * n // u - t * n // u - 1

    heights = [0] + [int(i <= K) for i in range(1, d)] + [0]
    exponents = [1 + a(p + i) + heights[i] - heights[i + 1] for i in range(d)]
    assert min(exponents) >= 1
    M = 0
    C = 0
    for e in exponents:
        C = 3 * C + 2**M
        M += e
    modulus = 2 ** (M + 2)
    residue = ((3 * 2**M - C) * pow(3**d, -1, modulus)) % modulus
    r = residue or modulus
    for _ in range(3):
        if unit_odd(r):
            break
        r += modulus
    else:
        raise AssertionError("No unit entrance in the registered three translations")
    bounded(C, modulus, r)
    states = [r]
    for e in exponents:
        numerator = 3 * states[-1] + 1
        assert numerator % 2**e == 0
        assert v2(numerator) == e
        states.append(numerator // 2**e)
        step_counter()
    assert all(unit_odd(x) for x in states)
    s = states[-1]
    assert r % 4 == s % 4 == 3
    assert 2**M * s == 3**d * r + C
    f = 3 + a(p + 1) - v2(9 * r + 5)
    allowed_pre = [h for h in (0, 1)
                   if (2 ** (1 + a(p + d - 1) + h) * s) % 9 in (4, 7)]
    assert allowed_pre == [heights[-2]]
    h = allowed_pre[0]
    assert f == heights[2]
    allowed_K = [k for k in range(1, d)
                 if int(k >= 2) == f and int(k == d - 1) == h]
    expected = ({1} if (f, h) == (0, 0) else
                {d - 1} if (f, h) == (1, 1) else
                {1} if (f, h) == (0, 1) and d == 2 else
                set(range(2, d - 1)) if (f, h) == (1, 0) else set())
    assert set(allowed_K) == expected and K in expected
    if (f, h) == (0, 1):
        assert d == 2 and K == 1
    if f == 0:
        assert K == 1
        assert Fraction(9 * r + 5, 2 ** (3 + a(p + 1))) == states[2]
        for i in range(2, d):
            assert v2(3 * states[i] + 1) == 1 + a(p + i)
            step_counter()
        assert a(p + d) == 1 and v2(3 * s + 1) == 1
    if h == 1:
        assert K == d - 1
        current = states[d - 1]
        for i in range(d - 2, 0, -1):
            flat = Fraction(2 ** (1 + a(p + i)) * current - 1, 3)
            assert flat == states[i] and unit_odd(flat)
            current = int(flat)
            step_counter()
        flat = Fraction(4 * current - 1, 3)
        rise = Fraction(2 * current - 1, 3)
        assert not unit_odd(flat) and rise == r and unit_odd(rise)
    return {"p": p, "duration": d, "plateau_length": K,
            "entry": r, "exit": s, "f": f, "predecessor_height": h,
            "exponents": exponents}


def local_row_audit(n: int, u: int) -> dict:
    digest = sha256()
    count = 0
    cases = {"00": 0, "01": 0, "10": 0, "11": 0}
    samples: dict[str, dict] = {}
    for p in range(u):
        if ((p + 1) * n // u - p * n // u - 1) != 1:
            continue
        for d in range(2, min(12, u - 1) + 1):
            q = p + d
            if ((q + 1) * n // u - q * n // u - 1) != 1:
                continue
            for K in range(1, d):
                COUNTS["local_trajectories"] += 1
                if COUNTS["local_trajectories"] > MAX_TRAJECTORIES:
                    raise RuntimeError("Registered trajectory cap exceeded")
                result = local_trajectory(n, u, p, d, K)
                count += 1
                tag = f"{result['f']}{result['predecessor_height']}"
                cases[tag] += 1
                digest.update((json.dumps(result, sort_keys=True) + "\n").encode())
                if tag not in samples or d > samples[tag]["duration"]:
                    samples[tag] = result
    return {"type": "local_row", "n": n, "u": u,
            "constructed_trajectories": count, "boundary_cases": cases,
            "stream_sha256": digest.hexdigest(), "samples": samples,
            "periodic_R1_claim": False}


def mixed_open_control() -> dict:
    increments = (1, 1, 0, 1, 0, 1, 1)
    controls = []
    for r, expected_exit, occupancy in ((1643, 1171, Fraction(4, 7)),
                                         (4795, 3415, Fraction(3, 7))):
        y = [Fraction(1), Fraction(1, 2), Fraction(1, 2),
             1 - occupancy / 2, 1 - occupancy / 2, Fraction(1), Fraction(1)]
        v = [Fraction(r)]
        for i, yi in enumerate(y):
            v.append((3 * v[-1] + yi) / 2 ** (1 + increments[i]))
            step_counter()
        assert v[6] == expected_exit
        for i, height in ((0, 0), (1, 1), (2, 1), (5, 0), (6, 0), (7, 1)):
            assert unit_odd(2**height * v[i])
        f = 3 + increments[1] - v2(9 * r + 5)
        pre = [h for h in (0, 1)
               if 2 ** (1 + increments[5] + h) * expected_exit % 9 in (4, 7)]
        assert f == 1 and pre == [0]
        assert (2 * v[4]).denominator == 7
        controls.append({"entry": r, "exit": expected_exit, "f": f,
                         "predecessor_height": 0,
                         "normalized_hidden_state": str(2 * v[4])})
    assert 2 * (Fraction(3, 7) + Fraction(4, 7)) == 2
    return {"type": "open_control", "common_weights": ["3/7", "0", "4/7"],
            "windows": controls, "periodic_R1_claim": False}


def main() -> None:
    start = perf_counter()
    emit(small_row_audit())
    for n, u in ((65, 41), (485, 306), (29, 18), (19, 10)):
        emit(local_row_audit(n, u))
    emit(mixed_open_control())
    emit({"type": "terminal", "complete": True, "counts": COUNTS,
          "local_rows": 4, "periodic_R1_witnesses_tested": 0,
          "LA4_graph_replays": 0, "elapsed_seconds": perf_counter() - start})


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        emit({"type": "failure", "error": type(exc).__name__, "message": str(exc),
              "counts": COUNTS})
        raise
