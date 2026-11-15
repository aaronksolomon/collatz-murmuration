"""Bounded complete-carrier analysis; see locked-rows-prereg.md."""

from __future__ import annotations

import argparse
import csv
import json
import resource
import time
from collections import Counter
from pathlib import Path

from collatz.locked_rows import CompletionBounds, LockedRow


class LimitReached(Exception):
    pass


def main() -> None:  # noqa: C901 — two fixed carriers and streaming partial coverage
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    begin = time.monotonic()
    transitions = 0
    summaries = []
    events = (args.output / "events.jsonl").open("x")
    active = {}

    def checkpoint(status: str) -> None:
        state = dict(
            status=status,
            seconds=time.monotonic() - begin,
            transitions=transitions,
            completed_rows=summaries,
            active_row=active,
        )
        events.write(json.dumps(state) + "\n")
        events.flush()
        (args.output / "status.tmp").write_text(json.dumps(state, indent=2) + "\n")
        (args.output / "status.tmp").replace(args.output / "status.json")
        print(json.dumps(state), flush=True)

    status = "completed"
    try:
        for row in (LockedRow(485, 306, 84, 53), LockedRow(1539, 971, 1054, 665)):
            bounds = CompletionBounds(row)
            counts = Counter()
            depths = Counter()
            hardest = []
            deepest = 0
            active = dict(n=row.n, u=row.u, minimum_cap=row.minimum_cap, processed=0)
            with (args.output / f"certificate-{row.n}.csv").open("x", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=["m", "j", "s", "x", "word", "reason", "descent"])
                writer.writeheader()
                for m in row.carrier():
                    if time.monotonic() - begin > 180 or transitions >= 10_000_000:
                        raise LimitReached
                    record = bounds.trace(m, 512)
                    writer.writerow(record)
                    transitions += record["j"]
                    active["processed"] += 1
                    counts[record["reason"]] += 1
                    depths[record["j"]] += 1
                    if record["j"] > deepest:
                        deepest = record["j"]
                        hardest = []
                    if record["j"] == deepest:
                        hardest.append(record)
                    if active["processed"] % 256 == 0:
                        file.flush()
                        active.update(counts=dict(counts), deepest=deepest)
                        checkpoint("running")
                        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 512 * 1024**2:
                            raise LimitReached
            summary = {**active, "counts": dict(counts), "depths": dict(depths), "deepest": deepest, "hardest": hardest}
            summaries.append(summary)
            (args.output / f"summary-{row.n}.json").write_text(json.dumps(summary, indent=2) + "\n")
            active = {}
            checkpoint("row-complete")
    except LimitReached:
        status = "partial-resource-cap"
    except Exception:
        status = "failed"
        raise
    finally:
        checkpoint(status)
        events.close()


if __name__ == "__main__":
    main()
