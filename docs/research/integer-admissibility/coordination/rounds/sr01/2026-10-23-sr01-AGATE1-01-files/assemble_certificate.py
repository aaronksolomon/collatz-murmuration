"""Assemble already reviewed SR01 witnesses; generate no trajectories."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent


def main() -> None:
    traces = {row["m"]: row for row in map(json.loads, (BASE / "prefixes.jsonl").read_text().splitlines())}
    minima = sorted(12 * k + r for k in range(7, 72) for r in (7, 11))
    witnesses = []
    for m in minima:
        trace = traces[m]
        if m == 703:
            j = 31
            kind = "minimum_product_deficit"
            x, s = trace["states"][j], trace["odd_counts"][j]
            if (x, s) != (3431, 21):
                raise ValueError("703 prefix differs")
            if min(trace["states"][:j + 1]) != m:
                raise ValueError("703 minimum guard")
            if not x * (3*m + 1) ** (41-s) < 2 ** (65-j) * m ** (42-s):
                raise ValueError("703 exact deficit does not hold")
        else:
            j = trace["first_descent"]
            kind = "strict_descent"
            if j is None or not 1 <= j <= 45:
                raise ValueError(f"Missing short descent for {m}")
            x, s = trace["states"][j], trace["odd_counts"][j]
            if not x < m:
                raise ValueError("Invalid descent")
        witnesses.append([m, kind, j, s, x])
    with (BASE / "minimal-certificate.csv").open("x", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["m", "reason", "j", "s_j", "x_j"])
        writer.writerows(witnesses)
    summary = {
        "domain": "130 native-residue minima in [87,867]",
        "records": len(witnesses),
        "strict_descent_count": sum(w[1] == "strict_descent" for w in witnesses),
        "minimum_product_deficit_count": sum(w[1] == "minimum_product_deficit" for w in witnesses),
        "maximum_witness_boundary": max(w[2] for w in witnesses),
        "last_witnesses": [w for w in witnesses if w[2] == max(q[2] for q in witnesses)],
        "sources": {
            "prefixes_sha256": hashlib.sha256((BASE / "prefixes.jsonl").read_bytes()).hexdigest(),
            "topaz_carrier_blob": "f24abdb42fca7d802a8db19aff9706c5b8713e52",
            "onyx_minimum_product_blob": "5c18556f387894280e2954ca37c2f370c124f6fd",
        },
    }
    with (BASE / "minimal-summary.json").open("x", encoding="utf-8") as stream:
        json.dump(summary, stream, indent=2)
        stream.write("\n")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
