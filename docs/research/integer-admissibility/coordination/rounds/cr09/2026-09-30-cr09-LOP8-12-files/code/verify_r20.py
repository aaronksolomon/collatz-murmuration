"""Independent factorial-based validation of saved R20 reach certificates."""

import json
import sys
from math import factorial
from pathlib import Path


def require(condition: bool, label: str) -> None:
    if not condition:
        raise ValueError(label)


def choose(n: int, r: int) -> int:
    return factorial(n) // (factorial(r) * factorial(n - r))


def verify(folder: Path) -> dict[str, object]:
    n, u, z = 217_976_794_617, 137_528_045_312, 80_448_749_305
    floor = 1 << 71
    rows = [json.loads(line) for line in (folder / "rows.jsonl").read_text().splitlines()]
    summary = json.loads((folder / "summary.json").read_text())
    status = json.loads((folder / "process_status.json").read_text())
    require(status == {"status": "finished", "exit_code": 0}, "process status")
    require(len(rows) == 31 and [row["k"] for row in rows] == list(range(1, 32)), "coverage")
    for row in rows:
        k = row["k"]
        quotient, residue = divmod(k * n, u)
        count = choose(quotient - 1, k - 1)
        if residue:
            count += choose(quotient, k - 1)
        b = (u - 1) // count
        upper = b * pow(3, k)
        require(row == {
            "k": k, "e_low": quotient, "e_high": quotient + bool(residue),
            "w_zero": count, "b_max": b, "endpoint_upper": upper,
            "below_floor": upper < floor,
        }, f"row {k}")
        require(count * b < u <= count * (b + 1), f"strict endpoint {k}")
    max_row = max(rows, key=lambda row: row["endpoint_upper"])
    cutoff_top = (32 * n) // u - 1
    cutoff = choose(cutoff_top, 31)
    dense_num, dense_den = u * pow(3, 37), 1 << 37
    require(cutoff >= u and n == u + z and 0 < z < u < 2**38, "cutoff and dense premises")
    expected = {
        "n": n, "u": u, "z": z, "floor": floor, "rows": 31,
        "cutoff_k": 32, "cutoff_top": cutoff_top, "cutoff_term": cutoff,
        "general_maximum_upper": max_row["endpoint_upper"], "general_maximum_k": max_row["k"],
        "general_nonfiring": max_row["endpoint_upper"] < floor,
        "dense_k_max": 37, "dense_upper_numerator": dense_num,
        "dense_upper_denominator": dense_den, "dense_nonfiring": dense_num < floor * dense_den,
        "target_states_enumerated": 0, "status": "complete",
    }
    require(summary == expected, "summary")
    return {"status": "pass", "rows_checked": len(rows), "cutoff_checked": True, "dense_bound_checked": True}


if __name__ == "__main__":
    print(json.dumps(verify(Path(sys.argv[1])), sort_keys=True))
