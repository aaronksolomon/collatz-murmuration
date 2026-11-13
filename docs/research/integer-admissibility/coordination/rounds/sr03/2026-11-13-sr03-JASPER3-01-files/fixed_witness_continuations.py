#!/usr/bin/env python3
"""The nine preregistered b=12 witnesses, at most 64 attached odd steps each.

This is a fixed certificate continuation, not a starting-value census.
See run.md, second preregistration, published commit 2b35d4ee7caf78bd0c8adbef99856da0c712a3e4.
All output files are created exclusively to preserve any existing evidence.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import resource
import signal
import time

ROOT = Path(__file__).resolve().parent
CATALOGUE_SHA256 = "e21c84c126d63254a727fa900a4730818ec72bb1447b3c41a656f9863868700c"
MAX_STEPS = 64
EXPECTED = {
    941051: (893265, 915263),
    322667: (242001, 258427),
    905209: (644433, 678907),
    1018361: (688173, 724987),
    490297: (294513, 310267),
    1129273: (635217, 678331),
    158369: (84561, 89083),
    1008289: (511026, 538363),
    484001: (242001, 245305),
}


def main() -> None:
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
    signal.alarm(60)
    started = time.monotonic()
    payload = (ROOT / "catalogue.jsonl").read_bytes()
    assert hashlib.sha256(payload).hexdigest() == CATALOGUE_SHA256
    rows = [json.loads(line) for line in payload.splitlines()]
    selected = [row for row in rows if row["b"] == 12 and row["native_three_unit_count"]]
    assert len(selected) == 9
    assert all(row["native_three_unit_count"] == 1 for row in selected)
    assert {row["first_three_unit_witness"]["entrance"] for row in selected} == set(EXPECTED)
    records = []
    with (ROOT / "continuation_run.log").open("x", encoding="utf-8") as log:
        def announce(message: str) -> None:
            print(message, flush=True)
            log.write(message + "\n")
            log.flush()

        announce("BEGIN: 9 fixed catalogue witnesses; 64 extra odd steps maximum each")
        with (ROOT / "continuations.jsonl").open("x", encoding="utf-8") as output:
            for row in selected:
                original = row["first_three_unit_witness"]
                entrance = original["entrance"]
                original_states = original["states"]
                lower, upper = original["band_interval"]
                assert (lower, upper) == EXPECTED[entrance]
                assert len(original_states) == 13 and original_states[0] == entrance
                assert all(value > 0 and value % 2 == 1 and value % 3 for value in original_states)
                assert all((1 << e) * original_states[j + 1] == 3 * original_states[j] + 1
                           for j, e in enumerate(row["word"]))
                assert lower == max(4255, (max(original_states) + 1) // 2)
                assert upper == min(915263, min(original_states))

                current = original_states[-1]
                extra_states, extra_exponents = [], []
                total_exponent, affine_constant = 0, 0
                status = "survived_horizon"
                for step in range(1, MAX_STEPS + 1):
                    numerator = 3 * current + 1
                    exponent = (numerator & -numerator).bit_length() - 1
                    next_odd = numerator >> exponent
                    assert exponent >= 1 and next_odd > 0 and next_odd % 2 == 1
                    affine_constant = 3 * affine_constant + (1 << total_exponent)
                    total_exponent += exponent
                    extra_exponents.append(exponent)
                    extra_states.append(next_odd)
                    current = next_odd
                    if current < lower:
                        status = "first_below_band_lower"
                        break

                count = len(extra_states)
                assert (1 << total_exponent) * current == 3**count * original_states[-1] + affine_constant
                assert 1 <= count <= MAX_STEPS
                assert all(value >= lower for value in extra_states[:-1])
                residual_upper = min(upper, min(extra_states))
                record = {
                    "b": 12,
                    "cut_index": row["cut_index"],
                    "entrance": entrance,
                    "original_states": original_states,
                    "original_word": row["word"],
                    "original_band_interval": [lower, upper],
                    "extension_states": extra_states,
                    "extension_exponents": extra_exponents,
                    "extra_odd_steps": count,
                    "status": status,
                    "final_odd_state": current,
                    "residual_minimum_interval": [lower, residual_upper] if residual_upper >= lower else None,
                    "affine_identity": {
                        "initial_odd_state": original_states[-1],
                        "odd_transitions": count,
                        "total_exponent": total_exponent,
                        "constant": affine_constant,
                    },
                }
                output.write(json.dumps(record, sort_keys=True) + "\n")
                output.flush()
                records.append(record)
                announce(f"entrance={entrance} lower={lower} steps={count} final={current} status={status}")

        summary = {
            "catalogue_sha256": CATALOGUE_SHA256,
            "preregistration_commit": "2b35d4ee7caf78bd0c8adbef99856da0c712a3e4",
            "witness_count": len(records),
            "per_witness_horizon": MAX_STEPS,
            "extra_odd_steps_total": sum(record["extra_odd_steps"] for record in records),
            "largest_extra_steps": max(record["extra_odd_steps"] for record in records),
            "rejected_count": sum(record["status"] == "first_below_band_lower" for record in records),
            "survivors": [record["entrance"] for record in records if record["status"] == "survived_horizon"],
        }
        with (ROOT / "continuation_summary.json").open("x", encoding="utf-8") as output:
            json.dump(summary, output, indent=2, sort_keys=True)
            output.write("\n")
        announce("SUMMARY: " + json.dumps(summary, sort_keys=True))
        announce(f"COMPLETE: elapsed_seconds={time.monotonic() - started:.6f}")
    signal.alarm(0)


if __name__ == "__main__":
    main()
