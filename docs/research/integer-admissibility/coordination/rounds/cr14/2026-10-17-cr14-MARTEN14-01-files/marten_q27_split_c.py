#!/usr/bin/env python3
"""MARTEN14/01: preregistered 5040 root-7 word rearrangements split C at the observed cap failure."""
import itertools
import json
import sys
import time

import marten_q27_paths as base

SPLIT = {
    "A": (0, 1),
    "B": tuple(range(2, 7)),
    "C1": (7, 8),
    "C2": tuple(range(9, 16)),
    "D": tuple(range(16, 19)),
    "E": tuple(range(19, 23)),
    "F": tuple(range(23, 26)),
    "G": (26,),
}
TAIL = ("B", "C1", "C2", "D", "E", "F", "G")
MAX_CASES = 5040


def all_joins(order):
    return 19 + sum(
        int(any(order[i] == a and order[i + 1] == b for i in range(len(order) - 1)))
        for a, b in [("A", "G"), ("F", "B"), ("C1", "C2")]
    )


def main():
    start = time.monotonic()
    base.CHAINS = SPLIT
    original = ("A", "B", "C1", "C2", "D", "E", "F", "G")
    old = base.calc(original)
    assert old["join_count"] == 20 and old["cap_ok"]
    counts = {}
    accepted = []
    records = []
    best = 0
    for count, perm in enumerate(itertools.permutations(TAIL), start=1):
        assert count <= MAX_CASES
        order = ("A",) + perm
        row = base.calc(order)
        assert row["scalar_product"] and row["scalar_moment"]
        assert row["join_count"] == all_joins(order)
        assert len(row["ids"]) == len(set(row["ids"])) == 27
        joins = row["join_count"]
        tag = f'{joins}/{int(row["legal"])}/{int(row["cap_ok"])}'
        counts[tag] = counts.get(tag, 0) + 1
        records.append({"order": row["order"], "join_count": joins,
                        "legal": row["legal"], "cap_ok": row["cap_ok"],
                        "first_cap_failure": row["first_cap_failure"]})
        if row["cap_ok"]:
            best = max(best, joins)
            accepted.append(row)
    assert len(records) == MAX_CASES
    max_witnesses = [r for r in accepted if r["join_count"] == best]
    summary = {
        "source": "MINK14/02 repaired Q27 source; one targeted split C=(7,8)+(9..15)",
        "scope": "A-first 7! complete permutations on one original source multiset",
        "scored_candidates": len(records),
        "checked_odd_transitions_with_control": 27 * (len(records) + 1),
        "counts_joins_legal_capped": counts,
        "number_capped": len(accepted),
        "best_capped_joins": best,
        "best_capped_witness_orders": [r["order"] for r in max_witnesses],
        "capped_with_21_or_more": sum(r["join_count"] >= 21 for r in accepted),
        "elapsed_seconds": round(time.monotonic() - start, 6),
    }
    result = {"summary": summary, "records": records,
              "best_witnesses": [{k:r[k] for k in (
                  "order","ids","starts","exps","terminals","join_count",
                  "wrong_joins","min_height","max_height","cap_ok"
              )} for r in max_witnesses[:12]]}
    blob = json.dumps(result, sort_keys=True, indent=2) + "\n"
    assert len(blob.encode()) < 1_000_000
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8") as fh:
            fh.write(blob)
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
