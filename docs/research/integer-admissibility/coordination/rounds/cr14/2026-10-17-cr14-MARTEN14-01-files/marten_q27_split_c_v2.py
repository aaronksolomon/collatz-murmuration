#!/usr/bin/env python3
"""MARTEN14/01 v2: same preregistered split-C finite domain, streamed bounded evidence."""
import itertools
import json
import os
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
OUTPUT_CAP = 1_000_000


def all_joins(order):
    return 19 + sum(
        int(any(order[i] == a and order[i + 1] == b for i in range(len(order) - 1)))
        for a, b in [("A", "G"), ("F", "B"), ("C1", "C2")]
    )


def selected(row):
    return {k: row[k] for k in (
        "order", "ids", "starts", "exps", "terminals",
        "join_count", "wrong_joins", "min_height",
        "max_height", "cap_ok",
    )}


def main():
    start = time.monotonic()
    if len(sys.argv) != 2:
        raise ValueError("usage: python3 marten_q27_split_c_v2.py split5040.json")
    out = sys.argv[1]
    journal = out + ".journal.jsonl"
    if os.path.exists(out) or os.path.exists(journal):
        raise FileExistsError("do not overwrite prior evidence")
    base.CHAINS = SPLIT
    original = ("A", "B", "C1", "C2", "D", "E", "F", "G")
    old = base.calc(original)
    assert old["join_count"] == 20 and old["cap_ok"]
    counts = {}
    accepted = 0
    best = 0
    best_witnesses = []
    first_21legal = None
    first_21capped = None
    completed = 0
    with open(journal, "x", encoding="utf-8") as fh:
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
            record = {
                "order": "|".join(order),
                "j": joins,
                "l": int(row["legal"]),
                "c": int(row["cap_ok"]),
                "f": row["first_cap_failure"],
            }
            fh.write(json.dumps(record, separators=(",", ":")) + "\n")
            fh.flush()
            if fh.tell() > OUTPUT_CAP - 200_000:
                raise ValueError("journal approaching output bound")
            completed = count
            if joins >= 21 and row["legal"] and first_21legal is None:
                first_21legal = selected(row)
            if row["cap_ok"]:
                accepted += 1
                if joins > best:
                    best = joins
                    best_witnesses = []
                if joins == best and len(best_witnesses) < 12:
                    best_witnesses.append(selected(row))
                if joins >= 21 and first_21capped is None:
                    first_21capped = selected(row)
    assert completed == MAX_CASES
    summary = {
        "source": "MINK14/02 repaired Q27, split C=(7,8)+(9..15)",
        "scope": "all A-first 7! permutations of B,C1,C2,D,E,F,G",
        "scored_candidates": completed,
        "checked_odd_transitions_with_control": 27 * (completed + 1),
        "counts_joins_legal_cap": counts,
        "number_capped": accepted,
        "best_capped_joins": best,
        "capped_with_21_or_more": sum(
            number for label, number in counts.items()
            if int(label.split("/")[0]) >= 21 and label.endswith("/1")
        ),
        "elapsed_seconds": round(time.monotonic() - start, 6),
    }
    result = {
        "summary": summary,
        "best_witnesses": best_witnesses,
        "first_21legal": first_21legal,
        "first_21capped": first_21capped,
    }
    blob = json.dumps(result, sort_keys=True, indent=2) + "\n"
    if len(blob.encode()) + os.path.getsize(journal) > OUTPUT_CAP:
        raise ValueError("combined output exceeds preregistered 1MiB limit")
    with open(out, "x", encoding="utf-8") as fh:
        fh.write(blob)
        fh.flush()
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
