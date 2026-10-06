#!/usr/bin/env python3
"""Stream a local census of near-critical prime-determinant IA rows."""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import signal
import time
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

import gmpy2

FIELDS = (
    "n",
    "u",
    "z",
    "rank",
    "u_offset",
    "determinant",
    "determinant_bits",
    "epsilon",
    "layer0_gate",
    "layer0_survivor",
    "primality_code",
    "primality_status",
    "composite_witness_base",
)


@dataclass
class Counters:
    lengths: int = 0
    rows: int = 0
    composite: int = 0
    probable_prime: int = 0
    definite_prime: int = 0
    witnessed_composite: int = 0
    layer0_survivors: int = 0


STOP_REQUESTED = False


def request_stop(_signum: int, _frame: object) -> None:
    """Request a clean stop after the current row."""
    global STOP_REQUESTED
    STOP_REQUESTED = True


def largest_positive_u(n: int) -> int:
    """Return the largest integer u for which 3**u < 2**n."""
    guess = max(1, int(n / math.log2(3)))
    two_n = 1 << n
    while pow(3, guess + 1) < two_n:
        guess += 1
    while pow(3, guess) >= two_n:
        guess -= 1
    return guess


def closest_coprime_rows(n: int, count: int) -> tuple[int, ...]:
    """Return the first ``count`` cycle-strip coprime u below the positive edge."""
    if count <= 0:
        raise ValueError("count must be positive")
    values: list[int] = []
    u = largest_positive_u(n)
    while u > 0 and len(values) < count:
        z = n - u
        if 0 < z < u and math.gcd(n, u) == 1:
            values.append(u)
        u -= 1
    if len(values) != count:
        raise ArithmeticError(f"n={n} supplied only {len(values)} rows")
    return tuple(values)


def _strong_mr_passes(value: int, base: int, odd_part: int, power_of_two: int) -> bool:
    """Return whether one base passes the strong probable-prime condition."""
    if math.gcd(base, value) != 1:
        return False
    residue = pow(base, odd_part, value)
    if residue in (1, value - 1):
        return True
    for _ in range(power_of_two - 1):
        residue = pow(residue, 2, value)
        if residue == value - 1:
            return True
    return False


def strong_mr_witness(value: int, max_base: int = 97) -> int | None:
    """Return a small strong Miller--Rabin compositeness witness, if found."""
    if value < 2:
        return 2
    trial_factors = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    if value in trial_factors:
        return None
    divisor = next((factor for factor in trial_factors if value % factor == 0), None)
    if divisor is not None:
        return divisor
    odd_part = value - 1
    power_of_two = 0
    while odd_part % 2 == 0:
        power_of_two += 1
        odd_part //= 2
    return next(
        (
            base
            for base in range(2, min(max_base, value - 1) + 1)
            if not _strong_mr_passes(value, base, odd_part, power_of_two)
        ),
        None,
    )


def atomic_json(path: Path, payload: dict[str, object]) -> None:
    """Replace a JSON checkpoint atomically."""
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n")
    os.replace(temporary, path)


def emit_event(stream: TextIO, event: str, **payload: object) -> None:
    """Append and flush one JSON event."""
    stream.write(json.dumps({"event": event, **payload}, sort_keys=True) + "\n")
    stream.flush()


def classify(code: int) -> str:
    """Return a stable label for GMP's three-valued primality result."""
    return {0: "composite", 1: "probable_prime", 2: "definite_prime"}[code]


def build_record(n: int, u: int, rank: int, positive_edge: int, log2_three: gmpy2.mpfr) -> dict[str, object]:
    """Build and audit one exact output record."""
    z = n - u
    determinant = (1 << n) - pow(3, u)
    if determinant <= 1 or math.gcd(n, u) != 1 or not (0 < z < u):
        raise ArithmeticError(f"invalid generated row {(n, u, z)}")
    epsilon = gmpy2.mpfr(n) - gmpy2.mpfr(u) * log2_three
    gate = gmpy2.mpfr(z) / gmpy2.mpfr(1 << 71)
    code = int(gmpy2.is_probab_prime(determinant, 50))
    witness = strong_mr_witness(determinant) if code == 0 else None
    return {
        "n": n,
        "u": u,
        "z": z,
        "rank": rank,
        "u_offset": positive_edge - u,
        "determinant": determinant,
        "determinant_bits": determinant.bit_length(),
        "epsilon": format(epsilon, ".70g"),
        "layer0_gate": format(gate, ".70g"),
        "layer0_survivor": int(0 < epsilon <= gate),
        "primality_code": code,
        "primality_status": classify(code),
        "composite_witness_base": "" if witness is None else witness,
    }


def update_counters(counters: Counters, record: dict[str, object]) -> None:
    """Update terminal counters from one record."""
    code = int(record["primality_code"])
    counters.rows += 1
    counters.layer0_survivors += int(record["layer0_survivor"])
    if code == 0:
        counters.composite += 1
        counters.witnessed_composite += int(record["composite_witness_base"] != "")
    elif code == 1:
        counters.probable_prime += 1
    else:
        counters.definite_prime += 1


def run(min_n: int, max_n: int, per_n: int, prefix: Path) -> Counters:
    """Run the exact row census and stream all artifacts."""
    if not (2 <= min_n <= max_n):
        raise ValueError("require 2 <= min_n <= max_n")
    if per_n <= 0:
        raise ValueError("per_n must be positive")

    prefix.parent.mkdir(parents=True, exist_ok=True)
    rows_path = prefix.with_name(prefix.name + "-rows.csv")
    events_path = prefix.with_name(prefix.name + "-events.jsonl")
    checkpoint_path = prefix.with_name(prefix.name + "-checkpoint.json")
    summary_path = prefix.with_name(prefix.name + "-summary.md")
    counters = Counters()
    started = time.time()

    with rows_path.open("w", newline="") as rows_stream, events_path.open("w") as events_stream:
        writer = csv.DictWriter(rows_stream, fieldnames=FIELDS)
        writer.writeheader()
        rows_stream.flush()
        emit_event(events_stream, "start", min_n=min_n, max_n=max_n, per_n=per_n)

        with gmpy2.context(gmpy2.get_context(), precision=256):
            log2_three = gmpy2.log2(gmpy2.mpfr(3))
            for n in range(min_n, max_n + 1):
                positive_edge = largest_positive_u(n)
                for rank, u in enumerate(closest_coprime_rows(n, per_n)):
                    record = build_record(n, u, rank, positive_edge, log2_three)
                    writer.writerow(record)
                    rows_stream.flush()
                    update_counters(counters, record)
                    if int(record["primality_code"]) > 0:
                        emit_event(
                            events_stream,
                            "retained",
                            n=n,
                            u=u,
                            z=record["z"],
                            status=record["primality_status"],
                        )
                    if STOP_REQUESTED:
                        break
                counters.lengths += 1
                if counters.lengths % 10 == 0 or STOP_REQUESTED:
                    elapsed = time.time() - started
                    payload = {
                        **vars(counters),
                        "last_n": n,
                        "status": "stopped" if STOP_REQUESTED else "running",
                        "elapsed_seconds": round(elapsed, 6),
                    }
                    atomic_json(checkpoint_path, payload)
                    emit_event(events_stream, "progress", **payload)
                    print(
                        f"[progress] n={n} rows={counters.rows} "
                        f"retained={counters.probable_prime + counters.definite_prime} "
                        f"elapsed={elapsed:.2f}s",
                        flush=True,
                    )
                if STOP_REQUESTED:
                    break

    final_status = "stopped" if STOP_REQUESTED else "complete"
    elapsed = time.time() - started
    final_payload = {
        **vars(counters),
        "last_n": min_n + counters.lengths - 1,
        "status": final_status,
        "elapsed_seconds": round(elapsed, 6),
    }
    atomic_json(checkpoint_path, final_payload)
    summary_path.write_text(
        "\n".join(
            (
                "# IA15 PL-0 Local Prime-Row Scout",
                "",
                f"- Status: `{final_status}`",
                f"- Exact domain: `{min_n} <= n <= {max_n}`, `{per_n}` closest coprime rows per length",
                f"- Completed lengths: `{counters.lengths}`",
                f"- Row records: `{counters.rows}`",
                f"- Composite: `{counters.composite}`",
                f"- Composite with recorded strong-MR witness: `{counters.witnessed_composite}`",
                f"- Conditional probable primes: `{counters.probable_prime}`",
                f"- GMP definite primes: `{counters.definite_prime}`",
                f"- Layer-0 survivor rows: `{counters.layer0_survivors}`",
                f"- Rows: `{rows_path}`",
                f"- Events: `{events_path}`",
                f"- Checkpoint: `{checkpoint_path}`",
                f"- Combined log: `{prefix}.log`",
                "- Command: `uv run python tools/probe_ia15_prime_rows.py "
                f"--min-n {min_n} --max-n {max_n} --per-n {per_n} "
                f"--output-prefix {prefix}`",
                f"- Elapsed seconds: `{elapsed:.6f}`",
                "",
                "Probable-prime status is conditional panel metadata, not a proof certificate or an infinitude claim.",
                "This scout does not test zero exclusion or the actual-cycle quotient window.",
                "",
            )
        )
    )
    print(f"[done] status={final_status} rows={counters.rows} elapsed={elapsed:.2f}s", flush=True)
    return counters


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-n", type=int, default=100)
    parser.add_argument("--max-n", type=int, default=1000)
    parser.add_argument("--per-n", type=int, default=3)
    parser.add_argument("--output-prefix", type=Path, required=True)
    args = parser.parse_args()
    signal.signal(signal.SIGINT, request_stop)
    signal.signal(signal.SIGTERM, request_stop)
    run(args.min_n, args.max_n, args.per_n, args.output_prefix)


if __name__ == "__main__":
    main()
