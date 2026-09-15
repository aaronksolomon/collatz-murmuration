"""Exact weighted first-inverse-crossing counts with a rigorous infinite tail."""

from __future__ import annotations

import argparse
import csv
import json
import time
from fractions import Fraction
from pathlib import Path

from tools.probe_dx_family_lab import Stream


def crossings(horizon: int):
    if horizon < 1:
        raise ValueError("positive horizon required")
    live = {0: 1}
    for b in range(1, horizon + 1):
        following: dict[int, int] = {}
        hits: dict[int, int] = {}
        for q, count in live.items():
            for bit in (0, 1):
                bucket = hits if 3 ** (q + bit) > 1 << b else following
                bucket[q + bit] = bucket.get(q + bit, 0) + count
        yield b, hits, following
        live = following


def tail_bound(depth: int) -> Fraction:
    return 32 * Fraction(31, 32) ** (depth + 1)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = Stream(args.output, {"schema": "dx-preimage-bound-v1", "horizon": 1024, "seconds": 60})
    status = "complete"
    cumulative = Fraction()
    short = {}
    completed = 0
    try:
        for depth, hits, live in crossings(1024):
            if time.monotonic() - output.start >= 60:
                status = "time_cap"
                break
            mass = sum((Fraction(count, 3**q) for q, count in hits.items()), Fraction())
            cumulative += mass
            if depth <= 24:
                short[depth] = cumulative
            output.emit(
                dict(
                    depth=depth,
                    hits=json.dumps(hits),
                    mass=str(mass),
                    cumulative=str(cumulative),
                    live=json.dumps(live),
                )
            )
            completed = depth
            if depth % 16 == 0:
                output.event("progress", depth=depth, cumulative=float(cumulative), tail=float(tail_bound(depth)))
        with (
            Path("working_data/direct_exclusion/DX-P0-01/rows.csv").open() as source,
            (args.output / "bounds.jsonl").open("x") as bounds,
        ):
            for row in csv.DictReader(source):
                h = int(row["depth"])
                if row["status"] != "complete" or h not in short:
                    continue
                finite = Fraction(row["density"])
                upper = finite + cumulative - short[h] + tail_bound(completed)
                record = dict(
                    cutoff=h,
                    completed_depth=completed,
                    short_union=str(finite),
                    first_cross_mass=str(cumulative),
                    upper=str(upper),
                    upper_decimal=float(upper),
                    unit_residual_lower=str(1 - Fraction(3, 2) * upper),
                    unit_residual_decimal=float(1 - Fraction(3, 2) * upper),
                )
                bounds.write(json.dumps(record) + "\n")
                bounds.flush()
                output.event(
                    "bound_done", cutoff=h, upper=float(upper), unit_residual_lower=float(1 - Fraction(3, 2) * upper)
                )
    except BaseException:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
