"""Exact prefix-barrier counts in finite dyadic root envelopes, without roots."""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_dx_family_lab import Row, Stream
from tools.probe_dx_prefix_cover import legal_prefix, root_interval


def prefix_layers(n: int, u: int, horizon: int):
    if not 0 < u < n or not 2 <= horizon <= n or 2 * u <= n:
        raise ValueError("require majority-odd row and 2 <= horizon <= n")
    counts = {0: 1}
    for depth in range(horizon + 1):
        if depth:
            following: dict[int, int] = {}
            for weight, count in counts.items():
                for bit in (0, 1):
                    if legal_prefix(n, u, depth, weight + bit):
                        following[weight + bit] = following.get(weight + bit, 0) + count
            counts = following
        yield depth, counts.copy()


def run_panel(n: int, u: int, horizon: int, output: Stream, deadline: float) -> None:
    initial = 1 << (horizon - 2)
    covered = failed_prefixes = previous = 0
    for depth, counts in prefix_layers(n, u, horizon):
        if time.monotonic() >= deadline:
            raise TimeoutError("envelope time ceiling")
        live = sum(counts.values())
        if depth < 2:
            continue
        failed = 2 * previous - live if depth > 2 else 0
        covered += failed * (1 << (horizon - depth))
        failed_prefixes += failed
        remaining = live * (1 << (horizon - depth))
        if covered + remaining != initial:
            raise ArithmeticError("dyadic root mass fails conservation")
        output.emit(
            dict(
                n=n,
                u=u,
                horizon=horizon,
                depth=depth,
                weight_counts=json.dumps(counts),
                legal_prefixes=live,
                new_failed_prefixes=failed,
                failed_prefixes=failed_prefixes,
                initial_roots=initial,
                excluded_roots=covered,
                surviving_roots=remaining,
                cover_pieces=failed_prefixes + live,
            )
        )
        previous = live
    output.event(
        "row_done",
        n=n,
        u=u,
        horizon=horizon,
        initial_roots=initial,
        excluded_roots=covered,
        surviving_roots=remaining,
        cover_pieces=failed_prefixes + live,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = Stream(args.output, {"schema": "dx-envelope-v1", "output": str(args.output), "seconds": 30})
    status = "complete"
    try:
        deadline = time.monotonic() + 30
        for n, u in ((27, 17), (100, 63), (149, 94), (485, 306), (997, 629), (1539, 971), (4701, 2966)):
            row = Row(n, u)
            upper = root_interval(row)[1]
            run_panel(n, u, min(n, upper.bit_length()), output, deadline)
        run_panel(217976794617, 137528045312, 75, output, deadline)
    except BaseException:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
