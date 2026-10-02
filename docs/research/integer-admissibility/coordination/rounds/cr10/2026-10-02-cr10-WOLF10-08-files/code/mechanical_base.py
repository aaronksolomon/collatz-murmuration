#!/usr/bin/env python3
"""MB-1: exact finite base for bounded mechanical-word integer entrances.

This checks entrance classes, not positive integer cycles. See ../run.md.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import time
from pathlib import Path

MAX_U = 255
MAX_CANDIDATES = 100_000
SECONDS = 40.0


def run(output: Path) -> dict:
    started = time.monotonic()
    digest = hashlib.sha256()
    powers3 = [3**j for j in range(MAX_U + 1)]
    report = {
        "experiment": "WOLF10-MB-1",
        "completed": False,
        "parameters": {"min_u": 2, "max_u": MAX_U, "max_n": 509,
                       "candidate_cap": MAX_CANDIDATES, "seconds_cap": SECONDS},
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "row_candidates": 0, "positive_rows": 0, "coprime_positive_rows": 0,
        "adverse_replays": 0, "physical_replay_steps": 0,
        "per_u": [], "counterexamples": [], "last_row": None,
        "scope": "Finite exact mechanical entrance test; no integer zero is asserted."
    }

    def save(reason: str) -> None:
        report["stop_reason"] = reason
        report["elapsed_seconds"] = time.monotonic() - started
        report["ordered_row_sha256"] = digest.hexdigest()
        output.parent.mkdir(parents=True, exist_ok=True)
        temporary = output.with_suffix(output.suffix + ".tmp")
        temporary.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        temporary.replace(output)

    for u in range(2, MAX_U + 1):
        counts = {"u": u, "rows_visited": 0, "positive_rows": 0,
                  "coprime_positive_rows": 0, "entrance_hits": 0}
        report["per_u"].append(counts)
        for z in range(1, u):
            if time.monotonic() - started >= SECONDS:
                save("time_limit")
                return report
            if report["row_candidates"] + report["adverse_replays"] >= MAX_CANDIDATES:
                save("candidate_limit")
                return report
            n = u + z
            report["last_row"] = [n, u, z]
            report["row_candidates"] += 1
            counts["rows_visited"] += 1
            modulus = 1 << n
            determinant = modulus - powers3[u]
            if determinant <= 1:
                digest.update(f"{n},{u},{z},outside\n".encode())
                continue
            report["positive_rows"] += 1
            counts["positive_rows"] += 1
            if math.gcd(u, z) == 1:
                report["coprime_positive_rows"] += 1
                counts["coprime_positive_rows"] += 1
            positions = [(t * n) // u for t in range(u)]
            numerator = sum((1 << j) * powers3[u - 1 - t]
                            for t, j in enumerate(positions))
            entrance = (-numerator * pow(powers3[u], -1, modulus)) % modulus
            entrance = entrance or modulus
            clearance = determinant * entrance - numerator
            digest.update(f"{n},{u},{z},{determinant},{numerator},{entrance},{clearance}\n".encode())
            if clearance > 0:
                continue
            counts["entrance_hits"] += 1
            report["adverse_replays"] += 1
            shift = (numerator - determinant * entrance) // (determinant * modulus)
            last_start = entrance + shift * modulus
            endpoint_numerator = powers3[u] * last_start + numerator
            assert endpoint_numerator % modulus == 0
            endpoint = endpoint_numerator // modulus
            ones = set(positions)
            state = last_start
            for j in range(n):
                bit = int(j in ones)
                assert state % 2 == bit, (n, u, last_start, j)
                state = (3 * state + 1) // 2 if bit else state // 2
                assert state > 0
                report["physical_replay_steps"] += 1
            assert state == endpoint
            report["counterexamples"].append({
                "n": n, "u": u, "z": z, "determinant": determinant,
                "mechanical_numerator": numerator, "least_entrance": entrance,
                "last_start_below_ceiling": last_start, "endpoint": endpoint,
                "endpoint_gt_two": endpoint > 2,
                "word": "".join("1" if j in ones else "0" for j in range(n))
            })
            if len(report["counterexamples"]) >= 32:
                save("adverse_safety_cap")
                return report
        if u % 32 == 0:
            save("checkpoint")
    assert report["row_candidates"] == MAX_U * (MAX_U - 1) // 2
    report["completed"] = True
    save("finite_domain_exhausted")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run(args.output)
    print(json.dumps({key: result[key] for key in
                      ("completed", "row_candidates", "positive_rows",
                       "coprime_positive_rows", "adverse_replays", "stop_reason",
                       "elapsed_seconds", "code_sha256", "ordered_row_sha256")}, indent=2))


if __name__ == "__main__":
    main()
