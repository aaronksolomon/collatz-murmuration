"""Stream an all-length universal-ancestry graph from a finite source bank."""

from __future__ import annotations

import argparse
import csv
import json
import resource
import sys
import time
from collections import Counter
from pathlib import Path
from typing import Any, Callable

from tools.probe_dx_family_lab import Stream
from tools.probe_dx_preimage_cover import TernaryCover, load_cover
from tools.probe_dx_preimage_finite import lower_survives
from tools.probe_dx_survivor_tails import LARGE_ROW


def memory_bytes() -> int:
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return int(value if sys.platform == "darwin" else value * 1024)


def source_trace(  # noqa: C901 -- separate universal/row stopping and durable cap branches
    root: int,
    n: int,
    u: int,
    horizon: int,
    step_cap: int = 2048,
    checkpoint: Callable[[dict[str, Any]], None] | None = None,
    visit: Callable[[int, int, str], None] | None = None,
    deadline: float = float("inf"),
) -> dict[str, Any]:
    """A finite upward stopping certificate rules out every longer upward word."""
    if root <= 0 or not 0 < u < n or horizon < 1 or step_cap < 1:
        raise ValueError("invalid source domain")
    state, weight, power3 = root, 0, 1
    upward_stop = row_stop = 0
    bits: list[str] = []
    max_bits = root.bit_length()
    status = "step_cap"
    depth = 0
    for depth in range(1, step_cap + 1):
        if depth % 64 == 1 and time.monotonic() >= deadline:
            depth -= 1
            status = "time_cap"
            break
        bit = state & 1
        bits.append(str(bit))
        weight += bit
        if bit:
            power3 *= 3
        state = (3 * state + 1) // 2 if bit else state // 2
        max_bits = max(max_bits, state.bit_length())
        if not row_stop and n * weight < u * depth:
            row_stop = depth
        if not upward_stop:
            if power3 <= 1 << depth:
                upward_stop = depth
            elif visit:
                if state <= root:
                    raise ArithmeticError("universal word lost strict integer growth")
                visit(state, depth, "".join(bits))
        if depth % 64 == 0 and checkpoint:
            checkpoint(dict(root=root, depth=depth, state=state, weight=weight, parity="".join(bits)))
        if upward_stop and (row_stop or depth >= horizon):
            status = "complete"
            break
    return dict(
        root=root,
        status=status,
        upward_stop=upward_stop,
        row_stop=row_stop,
        steps=depth,
        last_state=state,
        last_weight=weight,
        parity="".join(bits),
        max_state_bits=max_bits,
    )


def derive_forest(roots: list[int], parent: dict[int, int]) -> dict[int, int]:
    forest: dict[int, int] = {}
    for root in roots:
        ancestor = parent.get(root)
        if ancestor is not None and (ancestor >= root or ancestor not in forest):
            raise ArithmeticError("source bank is not closed under its selected ancestry")
        forest[root] = forest[ancestor] if ancestor is not None else root
    return forest


def run_panel(  # noqa: C901 -- explicit completion, censoring and certificate branches
    n: int,
    u: int,
    b: int,
    output: Stream,
    short_cover: TernaryCover,
    accepted,
    certificates,
    edges,
    edge_writer,
    summaries,
    seconds: float,
) -> str:
    scope = dict(n=n, u=u, bits=b)
    roots: list[int] = []
    deadline = output.start + seconds
    for attempt, root in enumerate(range(3, 1 << b, 4), 1):
        if lower_survives(root, b, n, u):
            roots.append(root)
            accepted.write(json.dumps(dict(**scope, root=root, attempt=attempt)) + "\n")
            if len(roots) % 128 == 0:
                accepted.flush()
        if attempt % 4096 == 0:
            accepted.flush()
            output.event("discovery", **scope, attempts=attempt, survivors=len(roots), rss=memory_bytes())
            if time.monotonic() >= deadline or len(roots) > 500000 or memory_bytes() > 512 * 2**20:
                output.event("discovery_cap", **scope, attempts=attempt, survivors=len(roots))
                return "discovery_cap"
    accepted.flush()
    output.event("bank_complete", **scope, attempts=attempt, survivors=len(roots))
    members = set(roots)
    parent: dict[int, int] = {}
    first_depth: dict[int, int] = {}
    failure: dict[int, int] = {}
    required: dict[int, tuple[int, int, int]] = {}
    edge_count = completed = max_upward = max_row = steps = 0
    status = "complete"
    first_unresolved = None
    strata = sorted({b, b + 8, b + 16, 2 * b, 4 * b, 8 * b})

    def checkpoint(record: dict[str, Any]) -> None:
        edges.flush()
        certificates.flush()
        output.event("source_checkpoint", **scope, **record, edges=edge_count, completed=completed)

    for source_index, root in enumerate(roots):
        local_edges: dict[int, int] = {}
        output.event("source_start", **scope, root=root, source_index=source_index)

        def visit(target: int, depth: int, word: str) -> None:
            nonlocal edge_count
            if target not in members or target in local_edges:
                return
            if edge_count >= 3000000:
                raise OverflowError("edge cap")
            local_edges[target] = depth
            edge_count += 1
            edge_writer.writerow(dict(**scope, source=root, target=target, depth=depth, parity=word))
            parent.setdefault(target, root)
            first_depth[target] = min(first_depth.get(target, depth), depth)

        try:
            record = source_trace(root, n, u, max(strata), checkpoint=checkpoint, visit=visit, deadline=deadline)
        except OverflowError:
            edges.flush()
            output.event("edge_cap", **scope, root=root, edges=edge_count)
            status = "edge_cap"
            first_unresolved = root
            break
        certificates.write(json.dumps(dict(**scope, **record, edges=len(local_edges))) + "\n")
        certificates.flush()
        edges.flush()
        if record["status"] != "complete":
            status = record["status"]
            first_unresolved = root
            break
        completed += 1
        failure[root] = record["row_stop"]
        steps += record["steps"]
        max_upward = max(max_upward, record["upward_stop"])
        max_row = max(max_row, record["row_stop"])
        if record["row_stop"]:
            if root in required and record["row_stop"] > required[root][0]:
                raise ArithmeticError(f"failure transfer mismatch: {root}, {required[root]}, {record}")
            for target, depth in local_edges.items():
                candidate = (record["row_stop"] - depth, root, depth)
                if target not in required or candidate < required[target]:
                    required[target] = candidate
        if completed % 256 == 0:
            output.event(
                "trace_progress", **scope, completed=completed, edges=edge_count, steps=steps, rss=memory_bytes()
            )
            if memory_bytes() > 512 * 2**20:
                status = "memory_cap"
                first_unresolved = roots[completed] if completed < len(roots) else None
                break
    if status != "complete":
        row = dict(
            **scope,
            status=status,
            survivors=len(roots),
            completed_sources=completed,
            first_unresolved_source=first_unresolved,
            edges=edge_count,
            covered_lower=len(parent),
            primitive_upper=len(roots) - len(parent),
            certified_primitive_below_unresolved=sum(x < first_unresolved and x not in parent for x in roots)
            if first_unresolved is not None
            else 0,
        )
        summaries.write(json.dumps(row) + "\n")
        summaries.flush()
        output.event("panel_partial", **row)
        return status

    forest = derive_forest(roots, parent)
    for root in roots:
        short = short_cover.lookup(root) is not None
        if short != (first_depth.get(root, 25) <= 24):
            raise ArithmeticError(f"independent cutoff-24 catalog mismatch at {root}")
        if parent.get(root) is not None and failure[root] and failure[parent[root]]:
            if failure[parent[root]] < failure[root]:
                raise ArithmeticError("selected source fails before target")
        output.emit(
            dict(
                **scope,
                root=root,
                root_mod3=root % 3,
                row_stop=failure[root],
                row_censored=not failure[root],
                certified_through=max(strata),
                primitive=root not in parent,
                short_covered=short,
                first_ancestor_depth=first_depth.get(root, 0),
                parent=parent.get(root, 0),
                representative=forest[root],
            )
        )
    for horizon in strata:
        survivors = [x for x in roots if not failure[x] or failure[x] > horizon]
        units = [x for x in survivors if x % 3]
        core = [x for x in survivors if x not in parent]
        unit_core = [x for x in core if x % 3]
        reps = {forest[x] for x in units}
        if any(failure[r] and failure[r] <= horizon for r in reps):
            raise ArithmeticError("conditional survivor set lost ancestor closure")
        row = dict(
            **scope,
            horizon=horizon,
            status="complete",
            all_depth_certified=True,
            survivors=len(survivors),
            units=len(units),
            primitives=len(core),
            unit_primitives=len(unit_core),
            unit_primitive_residues=dict(Counter(x % 9 for x in unit_core)),
            unit_target_representatives=len(reps),
            representative_residues=dict(Counter(x % 3 for x in reps)),
            late_covered_units=sum(first_depth.get(x, 0) > 24 for x in units),
            max_first_ancestor_depth=max((first_depth[x] for x in units if x in first_depth), default=0),
            row_censored=sum(not failure[x] for x in survivors),
            sources=len(roots),
            edges=edge_count,
            max_upward_stop=max_upward,
            max_observed_row_stop=max_row,
            trajectory_steps=steps,
        )
        summaries.write(json.dumps(row) + "\n")
        summaries.flush()
        output.event("stratum_done", **row)
    return "complete"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--scale", action="store_true")
    parser.add_argument("--seconds", type=float, default=180)
    args = parser.parse_args()
    if args.seconds <= 0:
        raise ValueError("positive time limit required")
    output = Stream(args.output, {**vars(args), "output": str(args.output), "schema": "dx-ancestry-bank-v1"})
    status = "complete"
    try:
        cover = load_cover(Path("working_data/direct_exclusion/DX-P0-01/antichains.csv"), 24)
        with (
            (args.output / "accepted.jsonl").open("x") as accepted,
            (args.output / "sources.jsonl").open("x") as certificates,
            (args.output / "edges.csv").open("x", newline="") as edges,
            (args.output / "summary.jsonl").open("x") as summaries,
        ):
            edge_writer = csv.DictWriter(edges, fieldnames=("n", "u", "bits", "source", "target", "depth", "parity"))
            edge_writer.writeheader()
            edges.flush()
            panels = (
                [(*LARGE_ROW, 24)] if args.scale else [(*row, b) for row in (LARGE_ROW, (5, 3)) for b in (12, 16, 20)]
            )
            for n, u, b in panels:
                status = run_panel(
                    n, u, b, output, cover, accepted, certificates, edges, edge_writer, summaries, args.seconds
                )
                if status != "complete":
                    break
    except BaseException:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
