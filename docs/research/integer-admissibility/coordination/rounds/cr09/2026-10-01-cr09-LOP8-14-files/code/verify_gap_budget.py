"""IBEX9: independently verify the saved P3 gap-budget partition.

Usage: verify_gap_budget.py SOURCE_ROOTS_JSONL BUDGET_RESULTS_DIRECTORY
Reads saved evidence only; prints its receipt without modifying any files.
The predicate uses forbidden pairs, independently of the worker's count.
"""

import hashlib
import json
import sys
from pathlib import Path
from typing import Any

SOURCE_SHA256 = "66bb3de81ab21cced5febf3aaf8ef8269c5339b70e1368393d90e1098c03bede"
U = 137528045312
A = 2**71
TYPE_KEYS = ("a1", "h1", "a2", "h2", "k", "h_plus")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def read_rows(data: bytes) -> list[dict[str, Any]]:
    return [json.loads(line) for line in data.splitlines()]


def verify(source: Path, output: Path) -> dict[str, Any]:
    source_bytes = source.read_bytes()
    require(hashlib.sha256(source_bytes).hexdigest() == SOURCE_SHA256,
            "Source hash mismatch")
    original = read_rows(source_bytes)
    result_bytes = (output / "roots.jsonl").read_bytes()
    results = read_rows(result_bytes)
    expected_roots = sorted(A + offset + 12 * j
                            for offset in (3, 11) for j in range(32))
    require([row["root"] for row in original] == expected_roots,
            "Source root coverage/order mismatch")
    require([row["root"] for row in results] == expected_roots,
            "Output root coverage/order mismatch")
    counts = dict(roots=0, types_checked=0, prior_rejected=0,
                  newly_rejected=0, survivors=0, retained_types=0,
                  removed_types=0)
    for before, after in zip(original, results, strict=True):
        retained, removed = [], []
        for item in before["types"]:
            a1, h1, a2, h2, k, hp = (item[key] for key in TYPE_KEYS)
            require(all(type(value) is int for value in (a1, h1, a2, h2, k, hp)),
                    "Noninteger type coordinate")
            require(1 <= a1 <= 85 and 1 <= a2 <= 85 and 2 <= k <= 85,
                    "Run length outside saved model")
            require(all(h in (1, 2, 3) for h in (h1, h2, hp)),
                    "Gap outside saved alphabet")
            require(a1 + a2 + k <= 95 < U, "Distinct-gap bound failed")
            forbidden = ((h1 == 3 and h2 == 3)
                         or (h1 == 3 and hp == 3)
                         or (h2 == 3 and hp == 3))
            if forbidden:
                removed.append(item)
            else:
                retained.append(item)
        if not before["types"]:
            status, counter = "prior_rejected", "prior_rejected"
        elif retained:
            status, counter = "local_survivor", "survivors"
        else:
            status, counter = "newly_rejected", "newly_rejected"
        expected = dict(root=before["root"], source_status=before["status"],
                        status=status, types=retained, budget_rejected_types=removed)
        require(after == expected,
                f"Partition, status or complete type payload mismatch: {before['root']}")
        counts["roots"] += 1
        counts["types_checked"] += len(before["types"])
        counts[counter] += 1
        counts["retained_types"] += len(retained)
        counts["removed_types"] += len(removed)

    require(counts == dict(roots=64, types_checked=95, prior_rejected=36,
                           newly_rejected=0, survivors=28, retained_types=79,
                           removed_types=16), "Recorded outcome mismatch")
    expected_summary = dict(input_sha256=SOURCE_SHA256, **counts, status="completed")
    require(json.loads((output / "summary.json").read_text()) == expected_summary,
            "Summary counters/status mismatch")
    require(json.loads((output / "process_status.json").read_text())
            == dict(status="completed", exit_code=0), "Process did not complete")
    root0 = next(row for row in results if row["root"] == A + 11)
    require([tuple(item[key] for key in TYPE_KEYS) for item in root0["types"]]
            == [(1, 3, 1, 1, 2, 1)], "Distinguished-root surviving type mismatch")
    return dict(status="verified", input_sha256=SOURCE_SHA256,
                output_sha256=hashlib.sha256(result_bytes).hexdigest(),
                **counts, r0=A + 11, r0_type=[1, 3, 1, 1, 2, 1],
                scope="saved local type partition; no global P3 realization")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    print(json.dumps(verify(Path(sys.argv[1]), Path(sys.argv[2])), sort_keys=True))
