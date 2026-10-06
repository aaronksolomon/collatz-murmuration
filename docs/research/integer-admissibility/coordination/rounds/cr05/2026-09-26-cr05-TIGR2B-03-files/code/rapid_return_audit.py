#!/usr/bin/env python3
"""Bounded checks of rapid-return arithmetic; no periodic witness is sought."""
from __future__ import annotations
import argparse
from datetime import datetime
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path
from zoneinfo import ZoneInfo


def now() -> str:
    return datetime.now(ZoneInfo("America/Los_Angeles")).isoformat()


def unit(x: int) -> bool:
    return x > 0 and x % 2 == 1 and x % 3 != 0


def exact_run(r: int, k: int) -> list[int] | None:
    if not unit(r) or r % 4 != 3:
        return None
    vals = [r]
    for _ in range(k):
        if (3 * r + 1) % 2:
            return None
        high = (3 * r + 1) // 2
        if not unit(high) or (3 * high + 1) % 4:
            return None
        s = (3 * high + 1) // 4
        if not unit(s) or s % 4 != 3:
            return None
        # Odd high/low states force precisely exponents 1 and 2.
        assert (3 * r + 1) % 4 == 2
        assert (3 * high + 1) % 8 == 4
        assert (2 * high) % 9 in (4, 7) and (4 * s) % 9 in (4, 7)
        assert s % 9 == 4 and s % 36 == 31
        assert s > r
        r = s
        vals.append(r)
    return vals


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    began = now()
    rows, starts = 0, 0
    examples: dict[int, dict] = {}
    for u in range(2, 129):
        for n in range(u + 1, 2 * u):
            if gcd(n, u) != 1 or 3 * n >= 5 * u or (1 << n) <= 3**u + 1:
                continue
            rows += 1
            assert rows <= 10000
            a = [((t + 1) * n // u) - (t * n // u) - 1 for t in range(u)]
            for p in range(u):
                starts += 1
                assert starts <= 500000
                assert [a[(p + j) % u] for j in range(3)] != [1, 1, 1]
                assert [a[(p + j) % u] for j in range(7)] != [0, 1, 0, 1, 0, 1, 0]
                if a[p] != 1:
                    continue
                k = 0
                while k < 4 and a[(p + 2 * (k + 1)) % u] == 1:
                    assert a[(p + 2 * k + 1) % u] == 0
                    k += 1
                assert k <= 3
                examples.setdefault(k, {"n": n, "u": u, "p": p,
                                         "factor": [a[(p + j) % u] for j in range(2 * k + 3)]})
    tested = 0
    arithmetic = []
    for k in (1, 2, 3):
        modulus = 1 << (3 * k + 2)
        valid = []
        for r in range(1, 65537):
            tested += 1
            assert tested <= 200000
            states = exact_run(r, k)
            predicted = unit(r) and (r + 5) % modulus == 0
            assert bool(states) == predicted, (k, r, states, predicted)
            if states:
                for j, state in enumerate(states):
                    assert Fraction(state + 5, r + 5) == Fraction(9, 8)**j
                valid.append(r)
        expected_min = modulus * (2 if k % 2 else 1) - 5
        assert min(valid) == expected_min
        arithmetic.append({"k": k, "modulus": modulus, "start_residue": modulus - 5,
                           "minimum_unit_entrance": min(valid), "minimum_states": exact_run(min(valid), k),
                           "valid_roots_through_65536": len(valid)})
    payload = {"started": began, "finished": now(), "rows": rows, "cyclic_starts": starts,
               "mechanical_examples": examples, "local_root_k_pairs": tested,
               "arithmetic": arithmetic,
               "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               "scope": "Finite checks of analytic candidate laws, not R1 admission or all-row enumeration."}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
