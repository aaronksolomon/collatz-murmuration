"""Stream actual integer tails from uniformly ranked legal parity prefixes."""

from __future__ import annotations

import argparse
import json
import random
import sys
import time
from pathlib import Path
from typing import Any

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_dx_family_lab import Stream
from tools.probe_dx_prefix_cover import legal_prefix

LARGE_ROW = (217976794617, 137528045312)
HORIZONS = (75, 100, 125, 150, 200, 300, 500, 1000)
POPULATION = 31122659145833916004


def prefix_completions(n: int, u: int, horizon: int) -> list[list[int]]:
    if not 0 < u < n or not 0 <= horizon <= n:
        raise ValueError("invalid row or horizon")
    counts = [[0] * (horizon + 2) for _ in range(horizon + 1)]
    for q in range(horizon + 1):
        counts[horizon][q] = int(legal_prefix(n, u, horizon, q))
    for b in range(horizon - 1, -1, -1):
        for q in range(b + 1):
            if legal_prefix(n, u, b, q):
                counts[b][q] = counts[b + 1][q] + counts[b + 1][q + 1]
    return counts


def unrank_prefix(counts: list[list[int]], rank: int) -> tuple[int, int, int, str]:
    """Uniform ranks give uniform words, hence uniform least cylinder roots."""
    if not 0 <= rank < counts[0][0]:
        raise ValueError("rank outside prefix population")
    horizon = len(counts) - 1
    powers = [3**q for q in range(horizon + 1)]
    root = endpoint = weight = 0
    bits = []
    for depth in range(horizon):
        zero = counts[depth + 1][weight]
        bit = int(rank >= zero)
        if bit:
            rank -= zero
        if (endpoint & 1) != bit:
            root += 1 << depth
            endpoint += powers[weight]
        endpoint = (3 * endpoint + 1) // 2 if bit else endpoint // 2
        weight += bit
        bits.append(str(bit))
    if rank:
        raise ArithmeticError("nonzero residual rank")
    return root, endpoint, weight, "".join(bits)


def trace_root(n: int, u: int, root: int, horizon: int, basin: int = 0, initial_depth: int = 75) -> dict[str, Any]:
    if root < 1 or not 0 <= initial_depth <= horizon <= n:
        raise ValueError("invalid trajectory domain")
    state = root
    weight = 0
    bits = []
    first_basin = 0 if root < basin else -1
    first_failure = 0
    max_bits = root.bit_length()
    initial_state = initial_weight = None
    for depth in range(1, horizon + 1):
        bit = state & 1
        bits.append(str(bit))
        weight += bit
        state = (3 * state + 1) // 2 if bit else state // 2
        max_bits = max(max_bits, state.bit_length())
        if first_basin < 0 and state < basin:
            first_basin = depth
        if depth == initial_depth:
            initial_state, initial_weight = state, weight
        if not legal_prefix(n, u, depth, weight):
            first_failure = depth
            break
    run = ((root + 1) & -(root + 1)).bit_length() - 1
    return dict(
        root=root,
        root_bits=root.bit_length(),
        root_mod3=root % 3,
        initial_run=run,
        initial_weight=initial_weight,
        initial_state=initial_state,
        first_failure=first_failure,
        first_basin=first_basin,
        last_depth=depth,
        last_weight=weight,
        last_state=state,
        max_state_bits=max_bits,
        parity="".join(bits),
    )


def survival(record: dict[str, Any], horizon: int, screened: bool = False) -> bool:
    passes = record["first_failure"] == 0 or record["first_failure"] > horizon
    if screened:
        passes = passes and record["root_mod3"] != 0 and (record["first_basin"] < 0 or record["first_basin"] > horizon)
    return passes


def main() -> None:  # noqa: C901 -- explicit sampling, replay and partial-run dispositions
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mode", choices=("uniform", "long-run"), default="uniform")
    parser.add_argument("--samples", type=int, default=100000)
    parser.add_argument("--seed", type=int, default=2026091301)
    parser.add_argument("--seconds", type=float, default=300)
    args = parser.parse_args()
    if args.samples < 1 or args.seconds <= 0:
        raise ValueError("positive ceilings required")
    output = Stream(args.output, {**vars(args), "output": str(args.output), "schema": "dx-survivor-tail-v1"})
    accepted = (args.output / "accepted.jsonl").open("x")
    summaries = (args.output / "summary.jsonl").open("x")
    status = "complete"
    n, u = LARGE_ROW
    counts = prefix_completions(n, u, 75)
    if counts[0][0] != POPULATION:
        raise ArithmeticError("prefix population disagrees with envelope count")
    rng = random.Random(args.seed)
    totals = {h: [0, 0] for h in HORIZONS}
    target = args.samples if args.mode == "uniform" else 1 << 15
    completed = worst_depth = 0
    unique_roots: set[int] = set()
    try:
        for index in range(target):
            if time.monotonic() - output.start >= args.seconds:
                status = "time_cap"
                break
            rank = rng.randrange(POPULATION) if args.mode == "uniform" else index
            if args.mode == "uniform":
                root, endpoint, weight, prefix = unrank_prefix(counts, rank)
            else:
                root, endpoint, weight, prefix = ((index + 1) << 60) - 1, None, None, None
            accepted.write(
                json.dumps(dict(index=index, rank=rank, root=root, prefix=prefix, endpoint=endpoint, weight=weight))
                + "\n"
            )
            accepted.flush()
            record = trace_root(n, u, root, 1000, 1 << 71)
            output.emit(dict(index=index, rank=rank, mode=args.mode, **record))
            if record["initial_state"] is None or (
                args.mode == "uniform"
                and (
                    record["initial_state"] != endpoint
                    or record["initial_weight"] != weight
                    or record["parity"][:75] != prefix
                )
            ):
                raise ArithmeticError("independent initial-prefix replay failed; root persisted")
            completed += 1
            unique_roots.add(root)
            for h in HORIZONS:
                totals[h][0] += survival(record, h)
                totals[h][1] += survival(record, h, True)
            if record["last_depth"] > worst_depth:
                worst_depth = record["last_depth"]
                output.event(
                    "worst_history",
                    index=index,
                    root=root,
                    depth=worst_depth,
                    first_failure=record["first_failure"],
                    initial_weight=record["initial_weight"],
                )
            if completed % 256 == 0:
                output.event(
                    "progress",
                    completed=completed,
                    target=target,
                    unique=len(unique_roots),
                    survival_counts=totals,
                    worst_depth=worst_depth,
                )
        for h in HORIZONS:
            summary = dict(
                mode=args.mode,
                status=status,
                population=POPULATION if args.mode == "uniform" else target,
                completed=completed,
                unique_roots=len(unique_roots),
                horizon=h,
                canonical_survivors=totals[h][0],
                screened_survivors=totals[h][1],
                worst_depth=worst_depth,
            )
            summaries.write(json.dumps(summary) + "\n")
            summaries.flush()
            output.event("horizon_done", **summary)
    except BaseException:
        status = "failed"
        raise
    finally:
        accepted.close()
        summaries.close()
        output.close(status)


if __name__ == "__main__":
    main()
