#!/usr/bin/env python3
"""FR07 PINE7: exact adjacent-run upper on the preregistered fixed domain."""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform
import signal
import sys
import time


def ceil_div(n: int, d: int) -> int:
    if n < 0 or d <= 0:
        raise ValueError("ceil_div requires nonnegative numerator and positive denominator")
    return (n + d - 1) // d


def floor_sum(n: int, m: int, a: int, b: int) -> int:
    """Sum floor((a*t+b)/m), 0 <= t < n, for nonnegative inputs."""
    if min(n, a, b) < 0 or m <= 0:
        raise ValueError("invalid floor-sum input")
    result = 0
    while True:
        if a >= m:
            result += (n - 1) * n * (a // m) // 2
            a %= m
        if b >= m:
            result += n * (b // m)
            b %= m
        y = a * n + b
        if y < m:
            return result
        n, b = divmod(y, m)
        m, a = a, m


def convergents(a: int, m: int) -> list[tuple[int, int]]:
    num, den = a, m
    p0, p1, q0, q1 = 0, 1, 1, 0
    result = []
    while den:
        quotient, remainder = divmod(num, den)
        p = quotient * p1 + p0
        q = quotient * q1 + q0
        result.append((p, q))
        p0, p1, q0, q1 = p1, p, q1, q
        num, den = den, remainder
    return result


def blocks(a: int, m: int, width: int) -> list[dict[str, int]]:
    by_denominator: dict[int, dict[str, int]] = {}
    for p, q in convergents(a, m):
        error = abs(a * q - m * p)
        bound = min(q, ceil_div(q * width + (q - 1) * error, m))
        record = {"p": p, "q": q, "D": error, "B": bound}
        if q not in by_denominator or bound < by_denominator[q]["B"]:
            by_denominator[q] = record
    return sorted(by_denominator.values(), key=lambda rec: rec["q"], reverse=True)


def greedy_upper(n: int, a: int, m: int, width: int) -> tuple[int, list[list[int]]]:
    remaining = n
    total = 0
    decomposition = []
    for rec in blocks(a, m, width):
        multiplicity, remaining = divmod(remaining, rec["q"])
        if multiplicity:
            total += multiplicity * rec["B"]
            decomposition.append([rec["q"], multiplicity, rec["B"]])
    if remaining:
        raise ArithmeticError("denominator-one block did not exhaust interval")
    return total, decomposition


def interval_count(n: int, m: int, a: int, offset: int, width: int, start: int = 0) -> int:
    shifted = offset + a * start
    return floor_sum(n, m, a, shifted + width) - floor_sum(n, m, a, shifted)


def fraction_record(value: Fraction) -> dict[str, int | str]:
    return {"numerator": value.numerator, "denominator": value.denominator, "exact": str(value)}


def valuation_two(n: int) -> int:
    if n <= 0:
        raise ValueError("valuation requires a positive integer")
    return (n & -n).bit_length() - 1


def validate_controls(log) -> dict[str, int]:
    floor_checks = 0
    uniform_checks = 0
    block_checks = 0
    for m in (4, 8, 16, 32, 64):
        for a in range(1, m, 2):
            for width in range(1, min(8, m - 1) + 1):
                seq = [int((a * t) % m >= m - width) for t in range(2 * m + 1)]
                prefix = [0]
                for item in seq:
                    prefix.append(prefix[-1] + item)
                for n in range(0, min(64, m) + 1):
                    true_max = 0
                    for start in range(m):
                        direct = prefix[start + n] - prefix[start]
                        count = interval_count(n, m, a, 0, width, start)
                        floor_checks += 1
                        if direct != count:
                            raise ArithmeticError(
                                f"floor-sum mismatch {(m,a,width,n,start,direct,count)}"
                            )
                        true_max = max(true_max, direct)
                    upper, _ = greedy_upper(n, a, m, width)
                    uniform_checks += 1
                    if true_max > upper:
                        raise ArithmeticError(
                            f"uniform upper failed {(m,a,width,n,true_max,upper)}"
                        )
                for rec in blocks(a, m, width):
                    q = rec["q"]
                    true_max = max(prefix[start + q] - prefix[start] for start in range(m))
                    block_checks += 1
                    if true_max > rec["B"]:
                        raise ArithmeticError(
                            f"block upper failed {(m,a,width,rec,true_max)}"
                        )
        log(f"toy modulus {m}: {floor_checks} floor checks, {uniform_checks} uniform checks")
    gate_checks = 0
    specs = (("AA",53,84,53), ("AB",53,84,41), ("BA",41,65,53))
    for ell in range(6, 22):
        for name, R, E, next_R in specs:
            r, next_r = R - ell, next_R - ell
            k = E - r
            m, a = 1 << (k + next_r), 3**R
            width, b = 1 << (k - 1), (a - 1) // 2
            for t in range(256):
                z = (1 << (r + 1)) * (2 * t + 1)
                image_plus_one = 2 * ceil_div(a * z, 1 << (E + 1))
                actual = valuation_two(image_plus_one) == next_r + 1
                residue = (a * t + b) % m
                gate = m // 2 - width <= residue < m // 2
                gate_checks += 1
                if actual != gate:
                    raise ArithmeticError(
                        f"run-gate mismatch {(ell,name,t,image_plus_one,residue,actual,gate)}"
                    )
    return {
        "floor_sum_checks": floor_checks,
        "uniform_greedy_checks": uniform_checks,
        "uniform_block_checks": block_checks,
        "exact_run_gate_checks": gate_checks,
    }


def run(output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    log_file = (output / "adjacent-run.log").open("w", encoding="utf-8")

    def log(message: str) -> None:
        print(message, flush=True)
        log_file.write(message + "\n")
        log_file.flush()

    log(f"Python {sys.version.split()[0]}; platform {platform.platform()}")
    log("Domain: ell6..21, h0..9, AA/AB/BA; 480 records; exact integers only.")
    controls = validate_controls(log)
    log(f"Controls passed: {json.dumps(controls,sort_keys=True)}")
    types = (
        {"pair": "AA", "R": 53, "E": 84, "next_R": 53, "strip_den": 48},
        {"pair": "AB", "R": 53, "E": 84, "next_R": 41, "strip_den": 220},
        {"pair": "BA", "R": 41, "E": 65, "next_R": 53, "strip_den": 220},
    )
    height_records = []
    row_count = 0
    with (output / "adjacent-runs.jsonl").open("w", encoding="utf-8") as rows:
        for ell in range(6, 22):
            for h in range(10):
                sum_greedy = 0
                sum_min = 0
                for spec in types:
                    R, E, next_R = spec["R"], spec["E"], spec["next_R"]
                    r, next_r = R - ell, next_R - ell
                    k = E - r
                    a, m, width = 3**R, 1 << (k + next_r), 1 << (k - 1)
                    b = (a - 1) // 2
                    interval_length = ceil_div(1 << (h + 75), spec["strip_den"] * (1 << (r + 2)))
                    upper, decomposition = greedy_upper(interval_length, a, m, width)
                    global_length = 1 << (h + 74 - r)
                    global_count = interval_count(global_length, m, a, b + m // 2, width)
                    record = {
                        "ell": ell, "h": h, **spec,
                        "r": r, "next_r": next_r, "k": k, "a": a, "m": m, "L": width,
                        "interval_length": interval_length,
                        "greedy_upper": upper,
                        "decomposition_q_multiple_bound": decomposition,
                        "global_length": global_length,
                        "global_count": global_count,
                        "minimum_valid_upper": min(upper, global_count),
                    }
                    rows.write(json.dumps(record, separators=(",", ":")) + "\n")
                    rows.flush()
                    row_count += 1
                    sum_greedy += upper
                    sum_min += min(upper, global_count)
                height_records.append({
                    "ell": ell, "h": h, "C_greedy": sum_greedy, "C_min": sum_min,
                    "normalized_greedy": fraction_record(Fraction(sum_greedy, 1 << h)),
                    "normalized_min": fraction_record(Fraction(sum_min, 1 << h)),
                })
            log(f"ell={ell}: {row_count}/480 pair records persisted")
    alpha_A = Fraction(3**53, 1 << 84)
    lengths = []
    for ell in range(6, 22):
        selected = [r for r in height_records if r["ell"] == ell]
        worst = max(selected, key=lambda r: Fraction(r["C_greedy"], 1 << r["h"]))
        worst_min = max(selected, key=lambda r: Fraction(r["C_min"], 1 << r["h"]))
        K = Fraction(worst["C_greedy"], 1 << worst["h"])
        K_min = Fraction(worst_min["C_min"], 1 << worst_min["h"])
        margin = Fraction(15319) - K
        exit_bound = margin / (1 + alpha_A)
        item = {
            "ell": ell, "K_greedy": fraction_record(K), "worst_h": worst["h"],
            "K_min": fraction_record(K_min), "worst_h_min": worst_min["h"],
            "margin": fraction_record(margin),
            "exit_weight_strict_lower": fraction_record(exit_bound),
            "positive": margin > 0,
        }
        lengths.append(item)
        log(f"ell={ell}: K={K} at h={worst['h']}; margin={margin}; "
            f"exit lower ~{float(exit_bound):.6f}; positive={margin>0}")
    summary = {
        "status": "complete", "domain": {"ell": [6,21], "h": [0,9], "pairs": ["AA","AB","BA"]},
        "row_count": row_count, "controls": controls, "python": sys.version,
        "platform": platform.platform(), "elapsed_seconds": time.monotonic() - started,
        "producer_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "rows_sha256": hashlib.sha256((output / "adjacent-runs.jsonl").read_bytes()).hexdigest(),
        "alpha_A": fraction_record(alpha_A),
        "lengths": lengths, "heights": height_records,
        "all_lengths_positive": all(r["positive"] for r in lengths),
    }
    (output / "adjacent-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    log(f"COMPLETE: {row_count} rows; all positive={summary['all_lengths_positive']}; "
        f"elapsed={summary['elapsed_seconds']:.3f}s")
    log_file.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("."))
    args = parser.parse_args()
    signal.alarm(60)
    run(args.output)

