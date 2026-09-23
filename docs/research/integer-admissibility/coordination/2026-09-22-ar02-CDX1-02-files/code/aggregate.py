#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    run_dir = Path(sys.argv[1])
    package = Path(sys.argv[2])
    expected = load(package / "evidence/prefix_tree_45.json")
    tree = load(run_dir / "tree.json")
    chunks = sorted((run_dir / "flat-chunks").glob("chunk-*.json"))
    if len(chunks) != 32:
        raise RuntimeError(f"expected 32 flat chunks, found {len(chunks)}")

    histogram: Counter[int] = Counter()
    rejected = overflow = unresolved = 0
    max_depth = 0
    max_state = 0
    intervals: list[tuple[int, int]] = []
    for path in chunks:
        data = load(path)
        first = int(data["first_index"])
        count = int(data["count"])
        intervals.append((first, first + count))
        rejected += int(data["rejected"])
        overflow += int(data["overflow"])
        unresolved += int(data["unresolved"])
        max_depth = max(max_depth, int(data["max_depth"]))
        max_state = max(max_state, int(data["max_state"]))
        histogram.update({int(k): int(v) for k, v in data["histogram"].items()})

    count = 1 << 30
    chunk = 1 << 25
    if intervals != [(i * chunk, (i + 1) * chunk) for i in range(32)]:
        raise RuntimeError("flat chunks do not partition [0,2^30)")
    aggregate = {
        "count": count,
        "rejected": rejected,
        "overflow": overflow,
        "unresolved": unresolved,
        "max_depth": max_depth,
        "max_state": str(max_state),
        "histogram": {str(k): histogram[k] for k in sorted(histogram)},
    }
    (run_dir / "flat-aggregate.json").write_text(
        json.dumps(aggregate, indent=2) + "\n", encoding="utf-8"
    )

    checks = {
        "flat_coverage": rejected == count,
        "flat_safe": overflow == unresolved == 0,
        "flat_max_depth": max_depth == 482,
        "flat_matches_retained": aggregate["histogram"] == expected["histogram"],
        "tree_coverage": tree["covered"] == count,
        "tree_safe": tree["overflow"] == tree["unresolved"] == 0,
        "tree_max_depth": tree["max_depth"] == 482,
        "tree_matches_retained": tree["histogram"] == expected["histogram"],
        "implementations_agree": tree["histogram"] == aggregate["histogram"],
    }
    result = {"status": "PASS" if all(checks.values()) else "FAIL", "checks": checks}
    (run_dir / "verification.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    if result["status"] != "PASS":
        raise RuntimeError(json.dumps(result, sort_keys=True))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
