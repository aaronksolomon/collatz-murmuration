"""Exact multiplicity quotient of root histories by odd count and endpoint."""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from collections import Counter
from pathlib import Path
from typing import Any

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_dx_envelope import prefix_layers
from tools.probe_dx_family_lab import Stream
from tools.probe_dx_prefix_cover import legal_prefix
from tools.probe_dx_survivor_tails import LARGE_ROW

State = tuple[int, int]
Data = tuple[int, int, int | None]  # multiplicity, two distinct low roots
Population = dict[State, Data]


def lift(state: State, bit: int) -> tuple[State, int]:
    q, endpoint = state
    if bit not in (0, 1) or not 0 <= endpoint < 3**q:
        raise ValueError("invalid endpoint state or root bit")
    value = endpoint + bit * 3**q
    parity = value & 1
    child = (q + parity, (3 * value + 1) // 2 if parity else value // 2)
    return child, parity


def combine(population: Population, state: State, data: Data) -> None:
    old = population.get(state)
    if old is None:
        population[state] = data
        return
    roots = sorted({root for root in (*old[1:], *data[1:]) if root is not None})
    population[state] = (old[0] + data[0], roots[0], roots[1] if len(roots) > 1 else None)


class QuotientOutput:
    def __init__(self, base: Path, args: dict[str, Any]):
        self.stream = Stream(base, {**args, "schema": "dx-history-quotient-v1"})
        self.handle = (base / "states.csv").open("x", newline="")
        self.writer = csv.DictWriter(
            self.handle, fieldnames=("depth", "kind", "parent_offset", "q", "endpoint", "count", "root0", "root1")
        )
        self.writer.writeheader()
        self.handle.flush()

    def population(self, depth: int, kind: str, population: Population, offset: int) -> None:
        for (q, endpoint), (count, root0, root1) in population.items():
            self.writer.writerow(
                dict(
                    depth=depth,
                    kind=kind,
                    parent_offset=offset,
                    q=q,
                    endpoint=endpoint,
                    count=count,
                    root0=root0,
                    root1=root1,
                )
            )
        self.handle.flush()

    def close(self, status: str) -> None:
        self.handle.close()
        self.stream.close(status)


def run_quotient(  # noqa: C901 -- atomic parent commits and explicit resource caps
    n: int,
    u: int,
    horizon: int,
    output: QuotientOutput,
    *,
    max_states: int = 250000,
    max_transitions: int = 4000000,
    deadline: float,
) -> dict[str, Any]:
    expected = {b: sum(counts.values()) for b, counts in prefix_layers(n, u, horizon)}
    population: Population = {(0, 0): (1, 0, None)}
    output.population(0, "layer", population, 0)
    transitions = 0
    for depth in range(1, horizon + 1):
        following: Population = {}
        delta: Population = {}
        rejected = 0
        parents = list(population.items())
        processed = 0
        status = "depth_complete"
        for state, data in parents:
            if time.monotonic() >= deadline or transitions + 2 > max_transitions:
                status = "time_cap" if time.monotonic() >= deadline else "transition_cap"
                break
            staged = []
            for bit in (0, 1):
                child, _ = lift(state, bit)
                roots = tuple(root + (bit << (depth - 1)) if root is not None else None for root in data[1:])
                staged.append((child, (data[0], *roots), legal_prefix(n, u, depth, child[0])))
            transitions += 2
            new_keys = {child for child, _, valid in staged if valid and child not in following}
            if len(following) + len(new_keys) > max_states:
                status = "state_cap"
                break
            for child, child_data, valid in staged:
                if valid:
                    combine(following, child, child_data)
                    combine(delta, child, child_data)
                else:
                    rejected += child_data[0]
            processed += 1
            if processed % 512 == 0:
                output.population(depth, "delta", delta, processed)
                delta.clear()
                output.stream.event(
                    "chunk",
                    depth=depth,
                    processed_parents=processed,
                    total_parents=len(parents),
                    next_states=len(following),
                    rejected_roots=rejected,
                    transitions=transitions,
                )
        output.population(depth, "delta", delta, processed)
        count = sum(value[0] for value in following.values())
        histogram = Counter(value[0] for value in following.values())
        record = dict(
            depth=depth,
            status=status,
            states=len(following),
            histories=count,
            independent_history_count=expected[depth],
            rejected_histories=rejected,
            merge_classes=sum(v for k, v in histogram.items() if k > 1),
            max_multiplicity=max(histogram, default=0),
            multiplicity_histogram=json.dumps(histogram),
            processed_parents=processed,
            total_parents=len(parents),
            transitions=transitions,
        )
        output.stream.emit(record)
        if status != "depth_complete":
            output.stream.event("partial_frontier", **record)
            return record
        if count != expected[depth]:
            raise ArithmeticError("quotient multiplicities disagree with independent prefix counts")
        output.population(depth, "layer", following, processed)
        output.stream.event("depth_done", **record)
        population = following
    return record


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = QuotientOutput(
        args.output,
        {"output": str(args.output), "horizon": 32, "seconds": 180, "max_states": 250000, "max_transitions": 4000000},
    )
    status = "complete"
    try:
        result = run_quotient(*LARGE_ROW, 32, output, deadline=time.monotonic() + 180)
        if result["status"] != "depth_complete":
            status = "partial"
    except BaseException:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
