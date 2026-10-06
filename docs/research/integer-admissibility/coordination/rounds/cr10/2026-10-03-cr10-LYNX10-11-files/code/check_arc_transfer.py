#!/usr/bin/env python3
"""CW-1: bounded exact algebra checks, not a positive-cycle search."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import json
import platform
import resource
import sys
import time

LIMITS = {"visits": 30000, "seconds": 30, "state_bits": 128,
          "memory_mib": 256, "output_bytes": 1048576}
COUNTS: Counter[str] = Counter()
START = time.monotonic()
LAST: dict[str, object] = {}


class RunLimit(RuntimeError):
    pass


def tick(kind: str, number: int = 1) -> None:
    COUNTS[kind] += number
    COUNTS["visits"] += number
    if COUNTS["visits"] > LIMITS["visits"]:
        raise RunLimit("visit cap")
    if time.monotonic() - START > LIMITS["seconds"]:
        raise RunLimit("wall cap")


def divisors(n: int) -> list[int]:
    result = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            result.append(d)
            if d * d != n:
                result.append(n // d)
    return sorted(result)


def mobius(n: int) -> int:
    value, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            value = -value
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    return -value if n > 1 else value


def phi(n: int) -> int:
    result, p = n, 2
    while p * p <= n:
        if n % p == 0:
            result -= result // p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        result -= result // n
    return result


def affine(word: tuple[int, ...]) -> tuple[int, int, list[int]]:
    exponent, numerator = 0, 0
    prefixes = [0]
    for e in word:
        assert e >= 1
        numerator = 3 * numerator + (1 << exponent)
        exponent += e
        prefixes.append(numerator)
    return exponent, numerator, prefixes


def cylinder(word: tuple[int, ...]) -> tuple[int, int, int, list[int]]:
    exponent, numerator, prefixes = affine(word)
    modulus = 1 << (exponent + 1)
    c = ((1 << exponent) - numerator) * pow(3 ** len(word), -1, modulus)
    return c % modulus, modulus, numerator, prefixes


def trajectory(y: int, word: tuple[int, ...]) -> list[int]:
    states = [y]
    assert y > 0 and y % 2 == 1
    for e in word:
        tick("odd_steps")
        numerator = 3 * states[-1] + 1
        valuation = (numerator & -numerator).bit_length() - 1
        assert valuation == e, (y, word, len(states), valuation)
        nxt = numerator >> e
        if nxt.bit_length() > LIMITS["state_bits"]:
            raise RunLimit("state bit cap")
        assert nxt > 0 and nxt % 2 == 1
        states.append(nxt)
    return states


def check_prefixes(states: list[int], word: tuple[int, ...],
                   prefixes: list[int]) -> int:
    y, endpoint = states[0], states[-1]
    common = gcd(y, endpoint)
    assert common == gcd(y, prefixes[-1])
    demand_factor = Fraction(3 ** len(word) * y + common, 3 ** len(word) * y)
    prefix_factor = Fraction(1)
    first = 0
    for j, state in enumerate(states[:-1], 1):
        tick("prefix_checks")
        prefix_factor *= Fraction(3 * state + 1, 3 * state)
        exact = Fraction(3 ** j * y + prefixes[j], 3 ** j * y)
        assert prefix_factor == exact
        absorbed = demand_factor <= prefix_factor
        assert absorbed == (common <= 3 ** (len(word) - j) * prefixes[j])
        if absorbed and first == 0:
            first = j
    assert first > 0
    COUNTS["first_step_absorbed" if first == 1 else "longer_prefix_needed"] += 1
    return first


def effective(a: int, b: int, endpoints: tuple[int, int] | None,
              e: int, length: int, numerator: int) -> tuple[int, int]:
    lo, hi = max(1, a), b
    if endpoints is not None:
        ap, bp = endpoints
        denominator = 3 ** length
        lo = max(lo, -(-((1 << e) * ap - numerator) // denominator))
        hi = min(hi, ((1 << e) * bp - numerator) // denominator)
    return lo, hi


def sieve(lo: int, hi: int, c: int, q: int, numerator: int) -> dict[int, int]:
    ds = divisors(numerator)
    if lo > hi:
        return {d: 0 for d in ds}
    multiples = {}
    for v in ds:
        t = 0 if v == 1 else (-c * pow(q, -1, v)) % v
        residue, period = c + q * t, q * v
        multiples[v] = (hi - residue) // period - (lo - 1 - residue) // period
    return {d: sum(mobius(s) * multiples[d * s] for s in divisors(numerator // d))
            for d in ds}


def main(output: Path) -> None:
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 ** 2, 256 * 1024 ** 2))
    resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
    source = Path(__file__).read_bytes()
    report: dict[str, object] = {
        "run": "LYNX10-CW-1", "started_utc": datetime.now(timezone.utc).isoformat(),
        "source_sha256": sha256(source).hexdigest(), "limits": LIMITS,
        "python": sys.version, "platform": platform.platform(),
        "scope": "Exact finite words, candidate windows and connected open paths; no cycle parent or forced population is supplied.",
        "templates": [], "repeated_controls": []}
    output.parent.mkdir(parents=True, exist_ok=True)

    def save(status: str) -> None:
        report.update(status=status, counts=dict(COUNTS), last_candidate=dict(LAST),
                      elapsed_seconds=time.monotonic() - START)
        data = (json.dumps(report, sort_keys=True, indent=2) + "\n").encode()
        if len(data) > LIMITS["output_bytes"]:
            raise RunLimit("output cap")
        output.with_suffix(".checkpoint.json").write_bytes(data)
        if status != "working":
            output.write_bytes(data)

    try:
        for length in (1, 2, 3):
            for word in product((1, 2, 3), repeat=length):
                c, q, numerator, prefixes = cylinder(word)
                e = sum(word)
                assert gcd(numerator, 6) == 1
                pool = []
                for t in range(numerator):
                    y = c + q * t
                    LAST.update(word=list(word), entrance=y)
                    tick("integer_candidates")
                    states = trajectory(y, word)
                    first = check_prefixes(states, word, prefixes)
                    pool.append((y, states[-1], gcd(y, numerator), first))
                end_lo, end_hi = pool[0][1], pool[-1][1]
                full_hi = q * numerator
                windows = [
                    ("full", 1, full_hi, None),
                    ("middle", max(1, full_hi // 5), 4 * full_hi // 5, None),
                    ("endpoint_clipped", 1, full_hi, (end_lo + 1, end_hi - 1)),
                    ("empty_before_cylinder", 1, c - 1, None)]
                rows = []
                for name, a, b, endpoints in windows:
                    lo, hi = effective(a, b, endpoints, e, length, numerator)
                    expected = {d: 0 for d in divisors(numerator)}
                    for y, endpoint, common, _ in pool:
                        tick("window_candidates")
                        original = (a <= y <= b and
                                    (endpoints is None or endpoints[0] <= endpoint <= endpoints[1]))
                        admitted = lo <= y <= hi
                        assert admitted == original
                        if admitted:
                            expected[common] += 1
                    calculated = sieve(lo, hi, c, q, numerator)
                    tick("sieve_comparisons", len(calculated))
                    assert calculated == expected, (word, name, expected, calculated)
                    if name == "full":
                        assert calculated == {d: phi(numerator // d) for d in divisors(numerator)}
                    if sum(calculated.values()) == 0:
                        COUNTS["empty_windows"] += 1
                    rows.append({"name": name, "lo": lo, "hi": hi, "gcd_counts": calculated})
                report["templates"].append({"word": word, "E": e, "C": numerator,
                                            "Q": q, "c": c, "windows": rows})
                COUNTS["templates"] += 1
                save("working")

        base = (1, 2, 1, 2, 2)
        _, base_c, base_prefixes = affine(base)
        assert base_c == 319
        for repeats in (1, 2, 4, 8):
            word = base * repeats
            c, q, total_c, _ = cylinder(word)
            assert total_c == base_c * sum(3 ** (5 * (repeats - 1 - j)) * 2 ** (8 * j)
                                           for j in range(repeats))
            for d in (1, 11, 29, 319):
                t = ((d - c) * pow(q, -1, base_c)) % base_c
                y = c + q * t
                LAST.update(word="base_repeated", repeats=repeats, divisor=d, entrance=y)
                tick("repeated_witnesses")
                assert y * 13 > 319 and y % 512 == 379
                states = trajectory(y, word)
                boundaries = states[::5]
                for j in range(repeats):
                    block = states[5 * j:5 * j + 6]
                    assert gcd(block[0], block[-1]) == d
                    assert gcd(block[0], 319) == d
                    check_prefixes(block, base, base_prefixes)
                assert all(a > b for a, b in zip(boundaries, boundaries[1:]))
                assert states[-1] > 2
                report["repeated_controls"].append({"repeats": repeats, "gcd": d,
                    "entrance": y, "boundaries": boundaries,
                    "omitted": ["mechanical entrance ceiling", "cyclic closure", "positive-zero parent"]})
                save("working")
        assert COUNTS["templates"] == 39
        assert COUNTS["repeated_witnesses"] == 16
        assert COUNTS["first_step_absorbed"] > 0 and COUNTS["longer_prefix_needed"] > 0
        save("completed")
    except Exception as exc:
        report["error"] = repr(exc)
        save("resource_limit" if isinstance(exc, RunLimit) else "failed")
        raise
    print(json.dumps({"status": report["status"], "counts": report["counts"],
                      "source_sha256": report["source_sha256"], "output": str(output)}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    main(parser.parse_args().output)
