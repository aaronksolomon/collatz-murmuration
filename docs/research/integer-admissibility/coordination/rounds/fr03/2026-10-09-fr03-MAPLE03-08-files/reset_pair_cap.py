"""MAPLE03/08 preregistered two-ended reset-pair upper counts.

All arithmetic is exact. The main domain is 50 counts, not an orbit search.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import platform
import time
from fractions import Fraction
from pathlib import Path

TOKEN = "MAPLE03-20261009-b915e043a7624cbf98d126e570ac3842"
MAX_SECONDS = 30
MAX_BITS = 4096
MAX_ITERATIONS = 256


def floor_sum(n: int, m: int, a: int, b: int) -> tuple[int, int]:
    """Return sum(floor((a*j+b)/m), j=0..n-1) and Euclidean iterations."""
    if n < 0 or m <= 0 or a < 0 or b < 0:
        raise ValueError("Expected n,a,b >= 0 and m > 0")
    ans = 0
    for iteration in range(1, MAX_ITERATIONS + 1):
        qa, a = divmod(a, m)
        qb, b = divmod(b, m)
        ans += qa * n * (n - 1) // 2 + qb * n
        y = a * n + b
        if max(ans.bit_length(), y.bit_length(), n.bit_length(), m.bit_length()) > MAX_BITS:
            raise RuntimeError("preregistered bit limit")
        if y < m:
            return ans, iteration
        n, b = divmod(y, m)
        m, a = a, m
    raise RuntimeError("preregistered Euclidean iteration limit")


def main(output: Path) -> None:
    started = time.monotonic()
    report = {
        "schema": "MAPLE03-08-v1", "claim_token": TOKEN,
        "prerecord_commit": "d8e860ecfa22687ee97e6556f50ba506adcae3b9",
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "environment": {"python": platform.python_version(), "platform": platform.platform()},
        "domain": {"ells": [47, 48, 49, 50, 51], "heights": list(range(10)),
                   "R": 94, "G": 55, "E": 149,
                   "source_cap": "0 < X+1 <= 2**(h+77)",
                   "actual_ARR_necessary_upper_relaxation": True},
        "counters": {"main_counts": 0, "floor_sum_checks": 0, "residue_checks": 0,
                     "max_euclidean_iterations": 0},
        "checks": [], "rows": [], "weighted_bounds": [], "checkpoints": [],
        "status": "running"
    }
    output.parent.mkdir(parents=True, exist_ok=True)

    def checkpoint(label: str) -> None:
        report["checkpoints"].append(label)
        report["elapsed_seconds"] = time.monotonic() - started
        output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        if report["elapsed_seconds"] > MAX_SECONDS:
            raise RuntimeError("preregistered elapsed-time limit")

    try:
        for i in range(512):
            n, m = (37 * i) % 128, 1 + (53 * i) % 127
            a, b = (71 * i + 3) % 256, (113 * i + 7) % 256
            value, steps = floor_sum(n, m, a, b)
            direct = sum((a * j + b) // m for j in range(n))
            report["counters"]["floor_sum_checks"] += 1
            if value != direct:
                report["checks"].append({"type": "floor_sum_failure", "i": i,
                                        "input": [n, m, a, b], "fast": value, "direct": direct})
                raise AssertionError("floor-sum mismatch")
        for i in range(512):
            A, p, k, j = 2 * ((31 * i) % 128) + 1, 1 + i % 8, 1 + (i // 8) % 8, (17 * i) % 64
            M, K = 2**p, 2**k
            ceiling = (A * (2 * j + 1) + M - 1) // M
            m, c, b = M * K // 2, M // 2, (A - 1) // 2
            left = ceiling % K == 0
            right = (A * j + b) % m >= m - c
            report["counters"]["residue_checks"] += 1
            if left != right:
                report["checks"].append({"type": "residue_failure", "i": i,
                                        "input": [A, p, k, j], "ceiling": ceiling})
                raise AssertionError("odd-residue equivalence mismatch")
        report["checks"].append({"type": "implementation_checks", "passed": True,
                                "floor_sum": 512, "odd_residue": 512})
        checkpoint("toy-checks-complete")
        A = 3**94
        for ell in [47, 48, 49, 50, 51]:
            r = 94 - ell
            rmin = (2 * ell - 9 + 2) // 3
            m, c, b = 2**(148 + rmin - r), 2**(148 - r), (A - 1) // 2
            weighted = Fraction(0)
            for h in range(10):
                n = 2**(h + 75 - r)
                plus, ip = floor_sum(n, m, A, b + c)
                base, ib = floor_sum(n, m, A, b)
                count = plus - base
                assert 0 <= count <= n
                report["rows"].append({"ell": ell, "h": h, "r": r, "r_next_min": rmin,
                    "n": n, "m": m, "c": c, "A": A, "b": b,
                    "floor_sum_plus": plus, "floor_sum_base": base, "count": count,
                    "iterations_plus": ip, "iterations_base": ib})
                weighted += Fraction(count, 2**h)
                report["counters"]["main_counts"] += 1
                report["counters"]["max_euclidean_iterations"] = max(
                    report["counters"]["max_euclidean_iterations"], ip, ib)
                if report["counters"]["main_counts"] > 50:
                    raise RuntimeError("preregistered main-count limit")
            report["weighted_bounds"].append({"ell": ell, "source_weight_upper": {
                "numerator": weighted.numerator, "denominator": weighted.denominator},
                "matching_vertex_loss_upper": {"numerator": 2 * weighted.numerator,
                                               "denominator": weighted.denominator}})
            checkpoint(f"ell-{ell}")
        report["status"] = "completed"
        checkpoint("final-certificate")
    except Exception as exc:
        report["status"] = "aborted"
        report["error"] = {"type": type(exc).__name__, "message": str(exc)}
        report["elapsed_seconds"] = time.monotonic() - started
        output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        raise
    print(json.dumps({"status": report["status"], "counters": report["counters"],
                      "bounds": report["weighted_bounds"],
                      "code_sha256": report["code_sha256"]}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    main(parser.parse_args().output)
