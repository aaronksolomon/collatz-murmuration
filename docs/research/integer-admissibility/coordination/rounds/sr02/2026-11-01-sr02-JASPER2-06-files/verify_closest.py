#!/usr/bin/env python3
"""Twelve fixed native closest-return controls preregistered in run.md."""
from __future__ import annotations

import hashlib
import json
import platform
import resource
import signal
import sys
import time
from decimal import Decimal, localcontext
from pathlib import Path

MAX_STEPS = 10_000
MAX_TOTAL = 120_000
MAX_BITS = 4096
CONTROL_STARTS = [3, 7, 3643]
LIFT_EXPONENTS = [3, 8, 16]
MERSENNE_EXPONENTS = [6, 12, 18, 24, 30, 36]


def require(ok: bool, label: str) -> None:
    if not ok:
        raise AssertionError(label)


def T(x: int) -> int:
    if x < 1:
        raise ValueError("Positive integer input required")
    return (3 * x + 1) // 2 if x & 1 else x // 2


def precision(x: int, error: int) -> dict[str, str]:
    if error == 0:
        return {"status": "EXACT_RETURN"}
    with localcontext() as ctx:
        ctx.prec = 40
        lx, le, l2 = Decimal(x).ln(), Decimal(error).ln(), Decimal(2).ln()
        return {"status": "NONZERO", "H_approx": str(lx / l2),
                "P_approx": str((lx - le) / l2), "Q_approx": str(1 - le / lx)}


def probe(x: int, label: str, parameter: int | None) -> tuple[dict, dict]:
    states = [x]
    seen = {x: 0}
    best = None
    best_time = 0
    a = 0
    two, three = 1, 1
    first_descent = None
    first_coefficient_hit = None
    repeat_at = None
    reason = "STEP_LIMIT"
    for k in range(1, MAX_STEPS + 1):
        previous = states[-1]
        a += previous & 1
        two *= 2
        if previous & 1:
            three *= 3
        y = T(previous)
        states.append(y)
        error = abs(y - x)
        if best is None or error < best:
            best, best_time = error, k
        if first_descent is None and y < x:
            first_descent = k
        if first_coefficient_hit is None and two > three:
            first_coefficient_hit = k
        if y in seen:
            repeat_at = seen[y]
            reason = "REPEATED_STATE"
            break
        seen[y] = k
        if y.bit_length() > MAX_BITS:
            reason = "STATE_SIZE_LIMIT"
            break
    require(best is not None, "nonempty observed path")
    first_min = min(range(1, len(states)), key=lambda j: abs(states[j] - x))
    require(first_min == best_time, "earliest whole-path minimizer")
    require(all(T(states[j]) == states[j + 1] for j in range(len(states)-1)),
            "native edge replay")
    odd_at_min = sum(v & 1 for v in states[:best_time])
    peak = max(states)
    complete = repeat_at is not None
    if complete:
        require(states[-1] == states[repeat_at], "recorded repeat")
        require(len(set(states[:-1])) == len(states)-1, "first repeat termination")
    if complete and label == "published_plus_one_control":
        require(best == 1, "published control all-time error one")
    if complete and label == "dyadic_lift_of_7":
        require(best == x // 2 and best_time == 1, "dyadic-lift exact closest return")
    digest = hashlib.sha256(("\n".join(map(str, states)) + "\n").encode()).hexdigest()
    record = {
        "family": label, "parameter": parameter, "start": x,
        "native_updates": len(states)-1,
        "completion": "ALL_TIME_CERTIFIED" if complete else "CENSORED",
        "stop_reason": reason, "repeated_state_first_time": repeat_at,
        "final_state": states[-1], "closest_error": best,
        "earliest_minimizing_time": best_time,
        "minimizing_endpoint": states[best_time],
        "signed_residual_at_minimum": states[best_time] - x,
        "odd_count_at_minimum": odd_at_min,
        "detuning_integer_at_minimum": 2**best_time - 3**odd_at_min,
        "first_numerical_descent": first_descent,
        "first_coefficient_contraction": first_coefficient_hit,
        "peak": peak, "peak_first_time": states.index(peak),
        "minimum_before_minimizer": min(states[:best_time]),
        "maximum_state_bit_length": peak.bit_length(),
        "final_selected_error": abs(states[-1]-x),
        "precision_display_only": precision(x, best), "state_stream_sha256": digest,
    }
    evidence = {"start": x, "family": label, "states": states,
                "state_stream_sha256": digest}
    return record, evidence


def main() -> None:
    resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
    signal.alarm(40)
    sys.set_int_max_str_digits(20000)
    started = time.monotonic()
    directory = Path(__file__).resolve().parent
    specifications = [(x, "published_plus_one_control", None) for x in CONTROL_STARTS]
    specifications += [(7 * 2**s, "dyadic_lift_of_7", s) for s in LIFT_EXPONENTS]
    specifications += [(2**r - 1, "mersenne_adversary", r) for r in MERSENNE_EXPONENTS]
    require(len(specifications) == 12, "exact preregistered domain size")
    results = []
    total = 0
    with (directory / "paths.jsonl").open("w", encoding="utf-8") as output:
        for x, label, parameter in specifications:
            record, evidence = probe(x, label, parameter)
            total += record["native_updates"]
            require(total <= MAX_TOTAL, "global native update limit")
            output.write(json.dumps(evidence, sort_keys=True) + "\n")
            output.flush()
            results.append(record)
            print(json.dumps(record, sort_keys=True), flush=True)
    payload = {
        "status": "PASS_AUTHOR_FIXED_CONTROLS", "python": platform.python_version(),
        "scope": "Twelve preregistered starts; no census or asymptotic inference",
        "native_updates": total, "all_time_certified": sum(
            r["completion"] == "ALL_TIME_CERTIFIED" for r in results),
        "censored": sum(r["completion"] == "CENSORED" for r in results),
        "elapsed_seconds": round(time.monotonic() - started, 6), "results": results,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "paths_sha256": hashlib.sha256((directory / "paths.jsonl").read_bytes()).hexdigest(),
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    payload["payload_sha256"] = hashlib.sha256(canonical).hexdigest()
    (directory / "closest-receipt.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": payload["status"], "native_updates": total,
                      "payload_sha256": payload["payload_sha256"]}), flush=True)
    signal.alarm(0)


if __name__ == "__main__":
    main()
