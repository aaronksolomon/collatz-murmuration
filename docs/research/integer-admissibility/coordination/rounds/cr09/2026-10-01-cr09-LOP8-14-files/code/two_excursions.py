"""Extend the frozen local root types by one composed incoming excursion."""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

U, Z = 137_528_045_312, 80_448_749_305
INPUT_HASH = "0a8bda5921f5c74b1b16b312a94a6940f6c7a52dabc927878a1dae664a1d9ab4"


def extend(row: dict) -> dict:
    if row["status"] == "rejected":
        return {"root": row["root"], "status": "prior_rejected", "tested": 0, "failures": {}, "types": []}
    r = row["root"]
    failures: Counter[str] = Counter()
    types = []
    tested = 0
    for first in row["types"]:
        a1, h1 = first["a"], first["h_minus"]
        for a2 in range(1, min(85, 6 * U // Z - a1) + 1):
            for h2 in range(1, 4):
                tested += 1
                if (h1 + h2) * U < (a1 + a2) * Z:
                    failures["canonical_suffix_height"] += 1
                    continue
                numerator = 2 ** (a1 + h2) * (2**h1 * r + 1) - (2**h2 - 1) * 3**a1
                if numerator % (3 ** (a1 + a2)):
                    failures["composed_ternary_cylinder"] += 1
                    continue
                types.append({
                    "a1": a1, "h1": h1, "a2": a2, "h2": h2,
                    "k": first["k"], "h_plus": first["h_plus"],
                    "nearest_height": h1 - (a1 * Z + U - 1) // U,
                    "outer_height": h1 + h2 - ((a1 + a2) * Z + U - 1) // U,
                    "ternary_modulus": 3 ** (a1 + a2),
                })
    return {
        "root": r, "status": "local_survivor" if types else "newly_rejected",
        "tested": tested, "failures": dict(failures), "types": types,
    }


def run(source: Path, output: Path) -> None:
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != INPUT_HASH:
        raise ValueError("Input changed; stop rather than reinterpret the registration")
    rows = [json.loads(line) for line in raw.splitlines()]
    if len(rows) != 64 or sum(len(row["types"]) for row in rows) != 65:
        raise ValueError("Frozen input coverage mismatch")
    counts: Counter[str] = Counter()
    checked = retained = 0
    with (output / "roots.jsonl").open("x") as stream:
        for original in rows:
            row = extend(original)
            stream.write(json.dumps(row, sort_keys=True) + "\n")
            stream.flush()
            counts[row["status"]] += 1
            checked += row["tested"]
            retained += len(row["types"])
            print(f"root={row['root']} status={row['status']} types={len(row['types'])}", flush=True)
    summary = {
        "status": "complete", "input_sha256": INPUT_HASH, "input_roots": len(rows),
        "statuses": dict(counts), "extension_checks": checked, "extended_types": retained,
        "max_total_run_length": 6 * U // Z, "neighbor_states_assigned": 0, "full_fibers_tested": 0,
    }
    (output / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    run(args.input, args.output_dir)
