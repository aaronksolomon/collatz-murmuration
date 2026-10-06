#!/usr/bin/env python3
"""Preregistered finite FS/RF algebra check; not an integer-cycle proof."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import platform
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Iterator


class BudgetError(RuntimeError):
    pass


class Budget:
    def __init__(self) -> None:
        self.started = time.monotonic()
        self.visits: Counter[str] = Counter()
        self.checks = 0
        self.last: dict = {}

    def tick(self, kind: str) -> None:
        self.visits[kind] += 1
        if sum(self.visits.values()) > 90_000:
            raise BudgetError("90,000 visit cap reached")
        if time.monotonic() - self.started > 40:
            raise BudgetError("40 second wall cap reached")

    def check(self, condition: bool, label: str) -> None:
        self.checks += 1
        if self.checks > 2_000_000:
            raise BudgetError("2,000,000 scalar-check cap reached")
        if not condition:
            raise AssertionError(label)


def profiles(a: list[int], budget: Budget) -> Iterator[tuple[int, ...]]:
    u = len(a)
    prefix = [0]

    def visit() -> Iterator[tuple[int, ...]]:
        budget.tick("prefix_nodes")
        t = len(prefix)
        if t == u:
            yield tuple(prefix + [0])
            return
        for height in range(prefix[-1] + a[t - 1] + 1):
            prefix.append(height)
            yield from visit()
            prefix.pop()

    yield from visit()


def run() -> dict:
    budget = Budget()
    report: dict = {
        "domain": "5<=n<=16, n/2<u<n, 2^n-3^u>1, all gcd branches",
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "python": platform.python_version(),
        "platform": platform.platform(),
        "limits": {"visits": 90000, "scalar_checks": 2000000, "wall_seconds": 40},
        "rows": [],
        "actual_zero_profiles": 0,
        "canonical_rotation_records": 0,
        "distinct_canonical_rotation_records": 0,
        "noncoprime_tie_fixture": None,
        "scope": "Finite algebra on temporal profiles; no asymptotic or cycle proof.",
    }
    try:
        for n in range(5, 17):
            for u in range(n // 2 + 1, n):
                D = (1 << n) - 3 ** u
                if D <= 1:
                    continue
                budget.last = {"n": n, "u": u}
                budget.tick("rows")
                z = n - u
                U = [(t * z) // u for t in range(u + 1)]
                m = [(t * n) // u for t in range(u + 1)]
                a = [U[t + 1] - U[t] for t in range(u)]
                maximum = tuple(U[:-1] + [0])
                rho_maximum = sum((1 << t) * 3 ** (u - 1 - t) for t in range(u))
                words: set[str] = set()
                numerators: list[int] = []
                masses: list[int] = []
                for L in profiles(a, budget):
                    budget.tick("profiles")
                    budget.last = {"n": n, "u": u, "L": list(L)}
                    j = [m[t] - L[t] for t in range(u)]
                    g = [a[t] + L[t] - L[t + 1] for t in range(u)]
                    word = "".join("1" + "0" * gap for gap in g)
                    budget.check(len(word) == n and word.count("1") == u, "word size")
                    budget.check(word.startswith("11"), "canonical two-bit prefix")
                    budget.check([i for i, bit in enumerate(word) if bit == "1"] == j,
                                 "one-position dictionary")
                    budget.check(word not in words, "profile-word injection")
                    words.add(word)
                    rho = sum((1 << j[t]) * 3 ** (u - 1 - t) for t in range(u))
                    numerators.append(rho)
                    report["actual_zero_profiles"] += int(rho % D == 0)
                    difference = rho - rho_maximum
                    budget.check(difference >= 0 and difference % 4 == 0, "integer mass")
                    mass = difference // 4
                    column_mass = sum(
                        (1 << (t - 2)) * ((1 << (maximum[t] - L[t])) - 1)
                        * 3 ** (u - 1 - t)
                        for t in range(2, u) if maximum[t] > L[t]
                    )
                    budget.check(mass == column_mass, "independent column mass")
                    masses.append(mass)
                    for s in range(u):
                        budget.tick("rotations")
                        budget.last["s"] = s
                        shifted = [j[(s + t) % u] + (n if s + t >= u else 0) - j[s]
                                   for t in range(u)]
                        K = tuple(m[t] - shifted[t] for t in range(u)) + (0,)
                        canonical = min(K) >= 0
                        expected = L[s] == 0 and (n * s) % u == 0
                        budget.check(canonical == expected, "RF1 canonical criterion")
                        old_root = (u - s) % u
                        budget.check(K[old_root] == -L[s] - int((n * s) % u != 0),
                                     "RF1 old-root obstruction")
                        if canonical:
                            report["canonical_rotation_records"] += 1
                            budget.check(K == tuple(L[(s + t) % u] for t in range(u)) + (0,),
                                         "RF1 cyclic height translation")
                            budget.check(sum(K) == sum(L), "RF1 equal area")
                            for t in range(u):
                                budget.check(K[t + 1] <= K[t] + a[t], "rotated legality")
                            contained = all(K[t] <= L[t] for t in range(u))
                            budget.check(not contained or K == L, "RF2 rotation antichain")
                            if K != L:
                                report["distinct_canonical_rotation_records"] += 1
                                budget.check(any(K[t] > L[t] for t in range(u))
                                             and any(K[t] < L[t] for t in range(u)),
                                             "RF2 both comparison signs")
                            if n == 10 and u == 6 and L == (0, 0, 1, 0, 0, 0, 0) and s == 3:
                                rho_K = sum((1 << shifted[t]) * 3 ** (u - 1 - t)
                                            for t in range(u))
                                report["noncoprime_tie_fixture"] = {
                                    "n": n, "u": u, "D": D, "s": s,
                                    "L": list(L), "K": list(K),
                                    "root_L": str(Fraction(rho, D)),
                                    "root_K": str(Fraction(rho_K, D)),
                                    "incomparable": K != L and not contained,
                                }
                N = len(words)
                budget.check(N <= math.comb(n, u), "all-gcd binomial upper bound")
                if math.gcd(n, u) == 1:
                    budget.check(n * N == math.comb(n, u), "coprime exact count")
                budget.check(len(set(numerators)) == N, "numerator injection")
                budget.check(len(set(masses)) == N, "exact-mass injection")
                budget.check(math.comb(n, u) ** 2 * (n + 1) <= (1 << (2 * n)),
                             "central-binomial square bound")
                if n <= 12:
                    independent: set[str] = set()
                    for positions in itertools.combinations(range(n), u):
                        budget.tick("binary_words")
                        bits = [0] * n
                        for pos in positions:
                            bits[pos] = 1
                        count = 0
                        nonnegative = True
                        for length, bit in enumerate(bits, 1):
                            count += bit
                            if n * count < u * length:
                                nonnegative = False
                                break
                        if nonnegative:
                            independent.add("".join(map(str, bits)))
                    budget.check(independent == words, "independent binary-word dictionary")
                residues = Counter(mass % D for mass in masses)
                shifted_counts: Counter[int] = Counter()
                for residue, count in residues.items():
                    shifted_counts[(rho_maximum + 4 * residue) % D] += count
                budget.check(shifted_counts == Counter(rho % D for rho in numerators),
                             "full spectral coefficient covariance")
                close_bits = 1
                while 3 * (1 << close_bits) < u:
                    close_bits += 1
                lift_counts: dict[str, int] = {}
                for b in sorted({0, 1, close_bits}):
                    modulus = 1 << (n - 2 + b)
                    inv_D = pow(D, -1, modulus)
                    count = len({(mass * inv_D) % modulus for mass in masses})
                    budget.check(count == N, "complete dyadic lift injection")
                    lift_counts[str(b)] = count
                report["rows"].append({
                    "n": n, "u": u, "gcd": math.gcd(n, u), "D": D,
                    "legal_profiles": N, "binomial": math.comb(n, u),
                    "mass_residues": len(residues), "lift_counts": lift_counts,
                })
        budget.check(report["noncoprime_tie_fixture"] is not None, "named tie fixture exists")
        report.update(status="complete", failure=None)
    except Exception as exc:
        report.update(status="incomplete_budget" if isinstance(exc, BudgetError) else "failed",
                      failure=f"{type(exc).__name__}: {exc}")
    report.update(counted_visits=sum(budget.visits.values()),
                  visit_counters=dict(budget.visits), scalar_checks=budget.checks,
                  elapsed_seconds=round(time.monotonic() - budget.started, 6),
                  last_case=budget.last)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = run()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output, sort_keys=True, indent=2))
    raise SystemExit(0 if output["status"] == "complete" else 1)
