#!/usr/bin/env python3
"""Exact bounded check of the height-one geometric language, not R1 admission."""
from __future__ import annotations
import argparse
import itertools
import json
import math
import platform
from pathlib import Path


def count_dp(a: list[int]) -> int:
    low, high = 1, 0
    for digit in a:
        low, high = low + high, digit * low + high
    return low


def factor_count(value: int) -> tuple[int, int]:
    exponents = []
    for prime in (2, 3):
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        exponents.append(exponent)
    assert value == 1, ("unexpected prime factor", value)
    return exponents[0], exponents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-u", type=int, default=80)
    parser.add_argument("--brute-max-u", type=int, default=12)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 3 <= args.max_u <= 80 or not 0 <= args.brute_max_u <= 12:
        parser.error("Registered limits: 3 <= max-u <= 80; 0 <= brute-max-u <= 12")
    report = {
        "status": "running",
        "python": platform.python_version(),
        "domain": {"max_u": args.max_u, "brute_max_u": args.brute_max_u,
                   "conditions": "u/2 < z < u; gcd(u,z)=1; 2**(u+z)-3**u>1"},
        "scope": "Height <= 1 legal bridges across records; not an R1 witness or cycle search",
        "row_schema": ["u", "z", "v2_of_exact_DP_count", "v3_of_exact_DP_count"],
        "count_encoding": "Each exact count equals 2**row[2] * 3**row[3]; cofactor verified as 1",
        "rows": [], "brute_rows": 0, "enumerated_strings": 0,
        "legal_brute_strings": 0, "first_failure": None,
    }
    current_row = None
    try:
        for u in range(3, args.max_u + 1):
            for z in range(u // 2 + 1, u):
                if math.gcd(u, z) != 1 or 2 ** (u + z) - 3 ** u <= 1:
                    continue
                current_row = [u, z]
                a = [((t + 1) * z) // u - (t * z) // u for t in range(u)]
                assert a[0] == 0 and a[1] == 1 and a[-1] == 1
                assert all(a[t] + a[(t + 1) % u] >= 1 for t in range(u))
                count = count_dp(a)
                expected = 2 ** (2 * z - u) * 3 ** (u - z - 1)
                assert count == expected, ("formula", u, z, count, expected)
                assert 9 * count * count * 8 ** (u - z) == 2 ** (u + z) * 9 ** (u - z)
                if u <= args.brute_max_u:
                    brute_count = 0
                    words = set()
                    for hidden in itertools.product((0, 1), repeat=u - 1):
                        report["enumerated_strings"] += 1
                        heights = (0,) + hidden + (0,)
                        if any(heights[t + 1] > heights[t] + a[t] for t in range(u)):
                            continue
                        brute_count += 1
                        word = tuple(a[t] + heights[t] - heights[t + 1] for t in range(u))
                        assert min(word) >= 0 and sum(word) == z
                        assert word not in words, ("gap-word collision", u, z, word)
                        words.add(word)
                    assert brute_count == count, ("enumeration", u, z, brute_count, count)
                    report["brute_rows"] += 1
                    report["legal_brute_strings"] += brute_count
                v2, v3 = factor_count(count)
                report["rows"].append([u, z, v2, v3])
        report["status"] = "passed"
    except Exception as exc:
        report["status"] = "failed"
        report["first_failure"] = {"row": current_row, "exception": repr(exc)}
        raise
    finally:
        report["row_count"] = len(report["rows"])
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, separators=(",", ":")) + "\n", encoding="utf-8")
        print(json.dumps({key: value for key, value in report.items() if key != "rows"}, indent=2))


if __name__ == "__main__":
    main()
