"""Whole-family R29 certificates for binary repeated blocks and one defect."""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def endpoint(u: int, z: int, ell: int, s: int, copies: int, bits: int) -> dict[str, int]:
    c, t = u - copies * ell, z - copies * s
    height = 2 * (c + ell)
    radius = height + bits
    bound = ell + c + radius - 1
    if not (copies >= 2 and c > 0 and 0 <= t <= c and 1 <= radius < u and bound < u):
        raise ValueError("endpoint failed the registered certificate")
    return {
        "copies": copies,
        "c": c,
        "t": t,
        "height_upper": height,
        "radius": radius,
        "factor_upper": bound,
        "factor_deficit": u - bound,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "splice-inputs.json"
    inputs = json.loads(source.read_text())
    target = inputs["target"]
    u, z = target["u"], target["z"]
    demand_lower = Fraction(target["log_demand"][0], 2 ** target["dyadic_bits"])
    if demand_lower <= 0 or len(inputs["blocks"]) != 12:
        raise ValueError("invalid registered input")
    mech_upper = Fraction(u, 3) * (1 + 1 / demand_lower)
    bits = max(0, mech_upper.numerator.bit_length() - mech_upper.denominator.bit_length())
    while 2**bits * mech_upper.denominator < mech_upper.numerator:
        bits += 1
    args.output_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    with (args.output_dir / "rows.jsonl").open("x") as stream:
        for block in inputs["blocks"]:
            ell, s = block["ell"], block["s"]
            if not 0 < s < ell:
                raise ValueError("invalid binary block counts")
            upper = min((u - 1) // ell, z // s, (u - z) // (ell - s))
            lower = max(2, (2 * u + 3 * ell + bits - 1) // (3 * ell) + 1)
            row = {
                **block,
                "minimum_rejected_copies": lower,
                "maximum_feasible_copies": upper,
                "mechanical_upper": [mech_upper.numerator, mech_upper.denominator],
                "b": bits,
            }
            if lower <= upper:
                row.update(
                    {
                        "status": "certified_R29_interval",
                        "repetition_counts_excluded": upper - lower + 1,
                        "lower_endpoint": endpoint(u, z, ell, s, lower, bits),
                        "upper_endpoint": endpoint(u, z, ell, s, upper, bits),
                    }
                )
            else:
                row.update({"status": "bound_does_not_fire", "repetition_counts_excluded": 0})
            rows.append(row)
            stream.write(json.dumps(row, sort_keys=True) + "\n")
            stream.flush()
            print(f"ell={ell} s={s} {row['status']} copies={lower}..{upper}", flush=True)
    summary = {
        "status": "complete",
        "families": len(rows),
        "b": bits,
        "certified_intervals": sum(r["status"] == "certified_R29_interval" for r in rows),
        "scope": "all binary orders within each named count family and excluded repetition interval",
        "words_enumerated": 0,
        "states_enumerated": 0,
    }
    (args.output_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main()
