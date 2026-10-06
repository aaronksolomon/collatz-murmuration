"""Apply P3's known at-most-one-gap-three condition to saved local types."""

import hashlib
import json
import sys
from pathlib import Path

INPUT_SHA256 = "66bb3de81ab21cced5febf3aaf8ef8269c5339b70e1368393d90e1098c03bede"


def main(source: Path, output: Path) -> None:
    data = source.read_bytes()
    if hashlib.sha256(data).hexdigest() != INPUT_SHA256:
        raise ValueError("Unregistered source")
    rows = [json.loads(line) for line in data.splitlines()]
    if len(rows) != 64 or sum(len(row["types"]) for row in rows) != 95:
        raise ValueError("Unexpected saved-data coverage")
    summary = dict(
        input_sha256=INPUT_SHA256, roots=64, types_checked=95,
        prior_rejected=0, newly_rejected=0, survivors=0, retained_types=0,
    )
    with (output / "roots.jsonl").open("x") as stream:
        for row in rows:
            kept, removed = [], []
            for item in row["types"]:
                if item["a1"] + item["a2"] + item["k"] >= 137528045312:
                    raise ValueError("Terminal gaps not known distinct")
                count = sum(item[key] == 3 for key in ("h1", "h2", "h_plus"))
                (kept if count <= 1 else removed).append(item)
            if not row["types"]:
                status = "prior_rejected"
                summary["prior_rejected"] += 1
            elif not kept:
                status = "newly_rejected"
                summary["newly_rejected"] += 1
            else:
                status = "local_survivor"
                summary["survivors"] += 1
            summary["retained_types"] += len(kept)
            result = dict(root=row["root"], source_status=row["status"],
                          status=status, types=kept, budget_rejected_types=removed)
            stream.write(json.dumps(result, sort_keys=True) + "\n")
            stream.flush()
            print(f"root={row['root']} retained={len(kept)} removed={len(removed)}", flush=True)
    summary["removed_types"] = 95 - summary["retained_types"]
    summary["status"] = "completed"
    (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary), flush=True)


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
