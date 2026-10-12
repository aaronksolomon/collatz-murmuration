#!/usr/bin/env python3
"""Bounded exact gate check for MAPLE04/FJ's one fixed numerical scalar."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import platform
import sys
import time

U_PERIOD = 137528045312
Z_SURPLUS = 80448749305
ROOT = (1 << 74) - 5
FLOOR = 1 << 71
MAX_STEPS = 10000
MAX_BITS = 4096
MAX_SECONDS = 5.0

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    x, total_exp = ROOT, 0
    rows = []
    prior_exp = None
    first_below_root = None
    stop = None
    for j in range(MAX_STEPS + 1):
        mech = (j * Z_SURPLUS) // U_PERIOD
        height = j + mech - total_exp
        rows.append({
            "phase": j, "integer": str(x), "incoming_exponent": prior_exp,
            "total_exponent": total_exp, "mechanical_U": mech,
            "canonical_height": height,
        })
        if j and x < ROOT and first_below_root is None:
            first_below_root = j
        failures = []
        if height < 0:
            failures.append("negative_canonical_height")
        if x < FLOOR:
            failures.append("below_required_floor")
        if failures:
            stop = {"kind": "FAIL_TARGET_GATE", "phase": j, "gates": failures}
            break
        if x.bit_length() > MAX_BITS:
            stop = {"kind": "INCONCLUSIVE_BIT_LIMIT", "phase": j}
            break
        if j == MAX_STEPS:
            stop = {"kind": "INCONCLUSIVE_STEP_LIMIT", "phase": j}
            break
        if time.monotonic() - started > MAX_SECONDS:
            stop = {"kind": "INCONCLUSIVE_TIME_LIMIT", "phase": j}
            break
        numerator = 3 * x + 1
        exponent = (numerator & -numerator).bit_length() - 1
        nxt = numerator >> exponent
        if exponent < 1 or nxt <= 0 or nxt % 2 != 1:
            raise ArithmeticError("Invalid exact odd-map transition")
        x = nxt
        total_exp += exponent
        prior_exp = exponent
    result = {
        "experiment": "MAPLE04-ROOTGATE/r1",
        "scope": "Only the explicit scalar x=2^74-5 from the FJ local control.",
        "root": str(ROOT), "floor": str(FLOOR),
        "row": {"u": U_PERIOD, "z": Z_SURPLUS},
        "limits": {"odd_steps": MAX_STEPS, "integer_bits": MAX_BITS,
                   "elapsed_seconds": MAX_SECONDS},
        "outcome": stop,
        "last_state": rows[-1],
        "recorded_states": len(rows),
        "first_below_root_diagnostic": first_below_root,
        "maximum_observed_integer_bits": max(int(r["integer"]).bit_length() for r in rows),
        "elapsed_seconds": time.monotonic() - started,
        "python": sys.version.split()[0],
        "platform": platform.system() + " " + platform.machine(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "certifies_full_row_exclusion": False,
        "minimum_root_assumption_used": False,
    }
    trace = out / "root_gate_trace.csv"
    with trace.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    result["trace_sha256"] = hashlib.sha256(trace.read_bytes()).hexdigest()
    (out / "root_gate_result.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
