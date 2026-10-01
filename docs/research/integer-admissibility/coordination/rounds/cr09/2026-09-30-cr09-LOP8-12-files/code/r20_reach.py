"""Registered finite certificates for the reach of CBR-R20 root bands."""

import argparse
import json
import math
from pathlib import Path

N = 217_976_794_617
U = 137_528_045_312
Z = 80_448_749_305
FLOOR = 2**71
CUTOFF = 32


def run(output: Path) -> None:
    """Stream the finite panel and preserve exact all-parameter bounds."""
    output.mkdir(parents=True, exist_ok=True)
    if (output / "rows.jsonl").exists():
        raise FileExistsError("Preserve the existing registered run; do not overwrite it")
    if not (N == U + Z and 0 < Z < U < 2**38):
        raise ValueError("Registered row premises failed")
    cutoff_top = CUTOFF * N // U - 1
    cutoff_term = math.comb(cutoff_top, CUTOFF - 1)
    if cutoff_term < U:
        raise ValueError("Registered depth cutoff failed; no automatic expansion")
    maximum = 0
    maximum_k = 0
    with (output / "rows.jsonl").open("x") as stream:
        for k in range(1, CUTOFF):
            e_low = k * N // U
            e_high = (k * N + U - 1) // U
            count = sum(math.comb(e - 1, k - 1) for e in range(e_low, e_high + 1))
            b_max = (U - 1) // count
            endpoint_upper = b_max * 3**k
            row = {
                "k": k,
                "e_low": e_low,
                "e_high": e_high,
                "w_zero": count,
                "b_max": b_max,
                "endpoint_upper": endpoint_upper,
                "below_floor": endpoint_upper < FLOOR,
            }
            stream.write(json.dumps(row, sort_keys=True) + "\n")
            stream.flush()
            print(f"k={k} W={count} endpoint_upper={endpoint_upper} below_floor={endpoint_upper < FLOOR}", flush=True)
            if endpoint_upper > maximum:
                maximum, maximum_k = endpoint_upper, k
    dense_numerator = U * 3**37
    dense_denominator = 2**37
    summary = {
        "n": N,
        "u": U,
        "z": Z,
        "floor": FLOOR,
        "rows": CUTOFF - 1,
        "cutoff_k": CUTOFF,
        "cutoff_top": cutoff_top,
        "cutoff_term": cutoff_term,
        "general_maximum_upper": maximum,
        "general_maximum_k": maximum_k,
        "general_nonfiring": maximum < FLOOR,
        "dense_k_max": 37,
        "dense_upper_numerator": dense_numerator,
        "dense_upper_denominator": dense_denominator,
        "dense_nonfiring": dense_numerator < FLOOR * dense_denominator,
        "target_states_enumerated": 0,
        "status": "complete",
    }
    (output / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    run(parser.parse_args().output_dir)
