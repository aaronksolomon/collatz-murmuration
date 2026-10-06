"""Replay cyclic quotient representatives under distinct-state capacity."""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_dx_cylinder_controls import bridge_from_word
from tools.probe_dx_family_lab import Row, Stream
from tools.probe_dx_prefix_cover import canonical_root_count, root_interval
from tools.probe_dx_small_atlas import cylinder, cylinder_filters


def score_representative(row: Row, length: int, word: tuple[int, ...]) -> dict:
    bridge = bridge_from_word(row, word)
    filters = cylinder_filters(row, bridge, length)
    head = int("".join(map(str, word[: length - 1])), 2)
    entrance = cylinder(length - 1, head)[0]
    root_count = canonical_root_count(length - 1, entrance, *root_interval(row))
    rho = sum(2 ** (row.positions[t] - bridge[t]) * 3 ** (row.u - 1 - t) for t in range(row.u))
    return dict(
        word="".join(map(str, word)),
        bridge=json.dumps(bridge),
        head_root_count=root_count,
        rho=rho,
        phase=rho % row.d,
        **filters,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    source_events = args.input.parent / "events.jsonl"
    last_event = json.loads(source_events.read_text().splitlines()[-1])
    if last_event["kind"] not in ("complete", "partial"):
        raise ValueError("source series must have a terminal event")
    output = Stream(args.output, {"schema": "dx-capacity-audit-v1", "input": str(args.input), "seconds": 120})
    status = "complete"
    try:
        with args.input.open() as handle:
            for index, source in enumerate(csv.DictReader(handle), 1):
                if time.monotonic() - output.start >= 120:
                    status = "time_cap"
                    break
                if index % 100000 == 0:
                    output.event("source_scan", source_records=index)
                if source["kind"] != "cyclic_survivor":
                    continue
                row = Row(int(source["n"]), int(source["u"]))
                length = int(source["ell"])
                word = tuple(map(int, f"{int(source['prefix_bits']):0{row.n}b}"))
                output.event(
                    "accepted_representative",
                    source_record=index,
                    n=row.n,
                    u=row.u,
                    ell=length,
                    word="".join(map(str, word)),
                    represented_paths=source["count"],
                )
                record = score_representative(row, length, word)
                output.emit(
                    dict(n=row.n, u=row.u, ell=length, source_record=index, represented_paths=source["count"], **record)
                )
                if record["cylinder_depth"] or record["phase"] == 0:
                    raise ArithmeticError("source predicate mismatch or apparent zero; witness persisted")
    except BaseException:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
