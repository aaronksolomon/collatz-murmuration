"""Count canonical legal words passing fixed-length odd cylinders.

At depth N the exact quotient state is (ones, last ell-1 bits). Cylinder
tests only use that state, N and the next bit. No endpoint-phase evaluation
or integer-root trajectory enumeration is used. Optional cyclic mode also
retains the first ell-1 bits and tests seam windows at completion. Different
nonwrapping fixed-length survivor sets are not claimed nested.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_dx_family_lab import Row, Stream
from tools.probe_dx_prefix_cover import interval_count, legal_prefix
from tools.probe_dx_small_atlas import cylinder

State = tuple[int, int] | tuple[int, int, int]
Population = dict[State, tuple[int, int]]  # (path count, representative prefix integer)


@lru_cache(maxsize=64)
def mechanical_numerators(row: Row) -> tuple[int, ...]:
    """The exact D-scaled odd-state profile of the mechanical periodic word."""
    values = [row.rho_mech]
    for gap in row.increments:
        value, remainder = divmod(3 * values[-1] + row.d, 1 << (gap + 1))
        if remainder:
            raise ArithmeticError("mechanical numerator update not integral")
        values.append(value)
    if values[-1] != values[0]:
        raise ArithmeticError("mechanical profile failed periodic return")
    return tuple(values[:-1])


def state_ceiling(row: Row, odd_index: int, height: int, phase_caps: bool = False) -> int:
    if phase_caps:
        return ((1 << height) * mechanical_numerators(row)[odd_index]) // row.d
    return int(row.root) if odd_index == 0 else ((1 << (height + 1)) * row.rho_mech - 1) // row.d


def window_rejection(
    row: Row, length: int, depth: int, weight: int, pattern: int, phase_caps: bool = False
) -> dict[str, int] | None:
    """Certificate for the newest completed window, or None if it passes/is absent."""
    if depth < length or not pattern & (1 << (length - 1)):
        return None
    start = depth - length
    odd_index = weight - pattern.bit_count()
    if not 0 <= odd_index < row.u:
        raise ArithmeticError("window odd index outside row")
    height = row.positions[odd_index] - start
    if height < 0:
        raise ArithmeticError("legal prefix produced a negative bridge height")
    cap = state_ceiling(row, odd_index, height, phase_caps)
    residue = cylinder(length, pattern)[0]
    if interval_count(residue, 1 << length, 1, cap):
        return None
    return dict(pattern=pattern, root_residue=residue, state_cap=cap, odd_index=odd_index, height=height)


def transition(
    row: Row, length: int, depth: int, state: State, bit: int, phase_caps: bool = False
) -> tuple[State, dict[str, int] | None] | None:
    """One legal next bit and its fixed-length window certificate."""
    weight, tail = state[:2]
    new_weight = weight + bit
    if not legal_prefix(row.n, row.u, depth + 1, new_weight):
        return None
    pattern = (tail << 1) | bit
    child = (new_weight, pattern & ((1 << (length - 1)) - 1))
    if len(state) == 3:
        head = (state[2] << 1) | bit if depth < length - 1 else state[2]
        child = (*child, head)
    return child, window_rejection(row, length, depth + 1, new_weight, pattern, phase_caps)


def seam_rejection(row: Row, length: int, state: State, phase_caps: bool = False) -> dict[str, int] | None:
    """Check the ell-1 windows crossing the seam of a completed word.

    Prefix and suffix of length ell-1 plus total weight determine every such
    start's physical position, odd index, height, and factor exactly.
    """
    if len(state) != 3 or state[0] != row.u:
        raise ValueError("completed cyclic head/tail state required")
    _, tail, head = state
    for suffix_length in range(length - 1, 0, -1):
        suffix = tail & ((1 << suffix_length) - 1)
        if not suffix & (1 << (suffix_length - 1)):
            continue
        prefix_length = length - suffix_length
        pattern = (suffix << prefix_length) | (head >> (length - 1 - prefix_length))
        odd_index = row.u - suffix.bit_count()
        start = row.n - suffix_length
        height = row.positions[odd_index] - start
        if height < 0:
            raise ArithmeticError("negative seam-start bridge height")
        cap = state_ceiling(row, odd_index, height, phase_caps)
        residue = cylinder(length, pattern)[0]
        if not interval_count(residue, 1 << length, 1, cap):
            return dict(pattern=pattern, root_residue=residue, state_cap=cap, odd_index=odd_index, height=height)
    return None


def direct_nonwrapping_pass(row: Row, word: tuple[int, ...], length: int) -> bool:
    """Direct word predicate for focused validation and witness replay only."""
    weight = 0
    pattern = 0
    for depth, bit in enumerate(word, 1):
        weight += bit
        pattern = ((pattern << 1) | bit) & ((1 << length) - 1)
        if not legal_prefix(row.n, row.u, depth, weight):
            raise ValueError("word is not canonical legal")
        if window_rejection(row, length, depth, weight, pattern) is not None:
            return False
    return True


@dataclass
class Budget:
    deadline: float
    max_transitions: int
    transitions: int = 0


class AutomatonOutput:
    fields = (
        "n",
        "u",
        "ell",
        "depth",
        "kind",
        "chunk",
        "weight",
        "tail",
        "head",
        "count",
        "prefix_bits",
        "parent_index",
        "bit",
        "pattern",
        "root_residue",
        "state_cap",
        "odd_index",
        "height",
    )

    def __init__(self, base: Path, args: dict[str, Any]):
        self.stream = Stream(base, {**args, "schema": "dx-window-v2"})
        self.states = (base / "states.csv").open("x", newline="")
        self.writer = csv.DictWriter(self.states, fieldnames=self.fields)
        self.writer.writeheader()
        self.states.flush()
        self.summary = (base / "summary.jsonl").open("x")
        self.unflushed = 0

    def state(self, row: Row, length: int, depth: int, kind: str, **fields: Any) -> None:
        self.writer.writerow(dict(n=row.n, u=row.u, ell=length, depth=depth, kind=kind, **fields))
        self.unflushed += 1
        if self.unflushed >= 1024:
            self.flush()

    def flush(self) -> None:
        self.states.flush()
        self.unflushed = 0

    def snapshot(self, row: Row, length: int, depth: int, population: Population) -> None:
        for index, (state, (count, prefix)) in enumerate(sorted(population.items())):
            self.state(
                row,
                length,
                depth,
                "layer_state",
                weight=state[0],
                tail=state[1],
                head=state[2] if len(state) == 3 else None,
                count=count,
                prefix_bits=prefix,
                parent_index=index,
            )
        self.flush()

    def finish_pair(self, record: dict[str, Any]) -> None:
        self.summary.write(json.dumps(record) + "\n")
        self.summary.flush()
        self.stream.event("pair_done", **record)

    def close(self, status: str) -> None:
        self.flush()
        self.states.close()
        self.summary.close()
        self.stream.close(status)


def add_population(population: Population, state: State, count: int, prefix: int) -> None:
    previous = population.get(state)
    population[state] = (count, prefix) if previous is None else (previous[0] + count, previous[1])


def flush_delta(
    output: AutomatonOutput,
    row: Row,
    length: int,
    depth: int,
    chunk: int,
    delta: Population,
    processed: int,
    parents: int,
    next_states: int,
    transitions: int,
) -> None:
    for state, (count, prefix) in sorted(delta.items()):
        output.state(
            row,
            length,
            depth,
            "accepted_delta",
            chunk=chunk,
            weight=state[0],
            tail=state[1],
            head=state[2] if len(state) == 3 else None,
            count=count,
            prefix_bits=prefix,
        )
    output.flush()
    output.stream.event(
        "chunk_checkpoint",
        n=row.n,
        u=row.u,
        ell=length,
        depth=depth,
        chunk=chunk,
        processed_parents=processed,
        total_parents=parents,
        accepted_states=next_states,
        attempted_transitions=transitions,
    )
    delta.clear()


def layer_record(
    row: Row,
    length: int,
    depth: int,
    status: str,
    population: Population,
    *,
    processed: int,
    parents: int,
    prior_paths: int,
    accepted_paths: int,
    rejected_paths: int,
    legal_edges: int,
    remaining_paths: int,
    transitions: int,
) -> dict[str, Any]:
    return dict(
        n=row.n,
        u=row.u,
        ell=length,
        depth=depth,
        status=status,
        states=len(population),
        accepted_prefix_paths=accepted_paths,
        rejected_prefix_paths=rejected_paths,
        prior_prefix_paths=prior_paths,
        processed_parents=processed,
        total_parents=parents,
        remaining_parent_paths=remaining_paths,
        legal_transitions=legal_edges,
        attempted_transitions=transitions,
        final_word_survivors=accepted_paths if depth == row.n and status == "depth_complete" else None,
    )


def run_pair(  # noqa: C901 -- explicit atomic-parent processing and durable cap dispositions
    row: Row,
    length: int,
    output: AutomatonOutput,
    budget: Budget,
    *,
    max_states: int = 200000,
    chunk_states: int = 1024,
    cyclic: bool = False,
    phase_caps: bool = False,
) -> dict[str, Any]:
    if length < 1 or max_states < 1 or not 1 <= chunk_states <= 1024:
        raise ValueError("invalid length/state/chunk ceiling")
    population: Population = {((0, 0, 0) if cyclic else (0, 0)): (1, 0)}
    output.stream.event("pair_start", n=row.n, u=row.u, ell=length, cyclic=cyclic, phase_caps=phase_caps)
    output.snapshot(row, length, 0, population)
    output.stream.emit(
        layer_record(
            row,
            length,
            0,
            "depth_complete",
            population,
            processed=0,
            parents=0,
            prior_paths=0,
            accepted_paths=1,
            rejected_paths=0,
            legal_edges=0,
            remaining_paths=0,
            transitions=budget.transitions,
        )
    )
    for depth in range(row.n):
        parents = sorted(population.items())
        prior_paths = sum(count for count, _prefix in population.values())
        next_population: Population = {}
        delta: Population = {}
        processed = accepted_paths = rejected_paths = legal_edges = chunk = 0
        processed_prior_paths = 0
        last_flush = time.monotonic()
        status = "depth_complete"
        for index, (state, (count, prefix)) in enumerate(parents):
            if time.monotonic() >= budget.deadline:
                status = "time_cap"
                break
            if budget.transitions + 2 > budget.max_transitions:
                status = "transition_cap"
                break
            staged = [(bit, transition(row, length, depth, state, bit, phase_caps)) for bit in (0, 1)]
            budget.transitions += 2
            new_keys = {
                edge[0]
                for _bit, edge in staged
                if edge is not None and edge[1] is None and edge[0] not in next_population
            }
            if len(next_population) + len(new_keys) > max_states:
                status = "state_cap"
                output.stream.event(
                    "uncommitted_parent",
                    n=row.n,
                    u=row.u,
                    ell=length,
                    depth=depth,
                    parent_index=index,
                    parent_state=state,
                    path_count=count,
                    prefix_bits=prefix,
                    proposed_new_states=sorted(new_keys),
                )
                break
            for bit, edge in staged:
                if edge is None:
                    continue
                child, certificate = edge
                legal_edges += 1
                representative = (prefix << 1) | bit
                if certificate is not None:
                    rejected_paths += count
                    output.state(
                        row,
                        length,
                        depth + 1,
                        "rejected",
                        chunk=chunk,
                        weight=child[0],
                        tail=child[1],
                        head=child[2] if len(child) == 3 else None,
                        count=count,
                        prefix_bits=representative,
                        parent_index=index,
                        bit=bit,
                        **certificate,
                    )
                else:
                    add_population(next_population, child, count, representative)
                    add_population(delta, child, count, representative)
                    accepted_paths += count
            processed += 1
            processed_prior_paths += count
            if processed % chunk_states == 0 or time.monotonic() - last_flush >= 2:
                flush_delta(
                    output,
                    row,
                    length,
                    depth + 1,
                    chunk,
                    delta,
                    processed,
                    len(parents),
                    len(next_population),
                    budget.transitions,
                )
                chunk += 1
                last_flush = time.monotonic()
        flush_delta(
            output,
            row,
            length,
            depth + 1,
            chunk,
            delta,
            processed,
            len(parents),
            len(next_population),
            budget.transitions,
        )
        record = layer_record(
            row,
            length,
            depth + 1,
            status,
            next_population,
            processed=processed,
            parents=len(parents),
            prior_paths=prior_paths,
            accepted_paths=accepted_paths,
            rejected_paths=rejected_paths,
            legal_edges=legal_edges,
            remaining_paths=prior_paths - processed_prior_paths,
            transitions=budget.transitions,
        )
        output.stream.emit(record)
        if status != "depth_complete":
            summary = dict(
                n=row.n,
                u=row.u,
                ell=length,
                status=status,
                depth=depth + 1,
                exact_survivors=None,
                accepted_partial_states=len(next_population),
                accepted_partial_paths=accepted_paths,
                remaining_parent_count=len(parents) - processed,
                remaining_parent_paths=prior_paths - processed_prior_paths,
                processed_parent_offset=processed,
                attempted_transitions=budget.transitions,
            )
            output.finish_pair(summary)
            return summary
        population = next_population
        output.snapshot(row, length, depth + 1, population)
        if not population:
            summary = dict(
                n=row.n,
                u=row.u,
                ell=length,
                status="closed",
                depth=depth + 1,
                exact_survivors=0,
                final_states=0,
                attempted_transitions=budget.transitions,
            )
            output.finish_pair(summary)
            return summary
    before_seam = sum(count for count, _prefix in population.values())
    if cyclic:
        filtered: Population = {}
        for index, (state, (count, prefix)) in enumerate(sorted(population.items())):
            if time.monotonic() >= budget.deadline:
                summary = dict(
                    n=row.n,
                    u=row.u,
                    ell=length,
                    status="seam_time_cap",
                    depth=row.n,
                    exact_survivors=None,
                    processed_seam_states=index,
                    accepted_seam_paths=sum(value[0] for value in filtered.values()),
                    before_seam=before_seam,
                    attempted_transitions=budget.transitions,
                )
                output.flush()
                output.finish_pair(summary)
                return summary
            certificate = seam_rejection(row, length, state, phase_caps)
            output.state(
                row,
                length,
                row.n,
                "seam_rejected" if certificate else "cyclic_survivor",
                weight=state[0],
                tail=state[1],
                head=state[2],
                count=count,
                prefix_bits=prefix,
                parent_index=index,
                **(certificate or {}),
            )
            if certificate is None:
                filtered[state] = (count, prefix)
            if index % 1024 == 0:
                output.flush()
                output.stream.event("seam_checkpoint", n=row.n, u=row.u, ell=length, processed=index + 1)
        output.flush()
        population = filtered
    survivors = sum(count for count, _prefix in population.values())
    summary = dict(
        n=row.n,
        u=row.u,
        ell=length,
        status="survivors" if survivors else "closed",
        depth=row.n,
        exact_survivors=survivors,
        final_states=len(population),
        before_seam=before_seam,
        attempted_transitions=budget.transitions,
    )
    output.finish_pair(summary)
    return summary


def selected_pairs(pairs: str, rows: str, lengths: str) -> list[tuple[Row, int]]:
    selected = []
    for item in pairs.split(","):
        if item.strip():
            n, u, length = (int(value) for value in item.split(":"))
            selected.append((Row(n, u), length))
    if bool(rows) != bool(lengths):
        raise ValueError("--rows and --lengths must be supplied together")
    for item in rows.split(","):
        if item.strip():
            row = Row(*(int(value) for value in item.split(":")))
            selected.extend((row, int(value)) for value in lengths.split(","))
    if not selected or any(not 1 <= length < row.n for row, length in selected):
        raise ValueError("require at least one pair with 1 <= ell < n")
    return list(dict.fromkeys(selected))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", default="", help="comma-separated n:u:ell triples")
    parser.add_argument("--rows", default="", help="optional rows n:u appended with every --lengths entry")
    parser.add_argument("--lengths", default="")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--cyclic", action="store_true", help="retain head and check all seam windows")
    parser.add_argument("--phase-caps", action="store_true", help="use exact mechanical odd-phase ceilings")
    parser.add_argument("--max-states", type=int, default=50000, help="maximum accepted states in one layer")
    parser.add_argument(
        "--max-transitions", type=int, default=2000000, help="attempted-transition ceiling per row/ell pair"
    )
    parser.add_argument("--chunk-states", type=int, default=1024)
    parser.add_argument("--seconds", type=float, default=600)
    args = parser.parse_args()
    if min(args.max_states, args.max_transitions) < 1 or not 1 <= args.chunk_states <= 1024 or args.seconds <= 0:
        parser.error("invalid resource ceiling")
    try:
        pairs = selected_pairs(args.pairs, args.rows, args.lengths)
    except ValueError as error:
        parser.error(str(error))
    output = AutomatonOutput(args.output, {**vars(args), "output": str(args.output)})
    deadline = time.monotonic() + args.seconds
    series_transitions = 0
    status = "complete"
    try:
        for row, length in pairs:
            budget = Budget(deadline, args.max_transitions)
            result = run_pair(
                row,
                length,
                output,
                budget,
                max_states=args.max_states,
                chunk_states=args.chunk_states,
                cyclic=args.cyclic,
                phase_caps=args.phase_caps,
            )
            series_transitions += budget.transitions
            output.stream.event("series_progress", attempted_transitions=series_transitions)
            if result["status"] in ("state_cap", "time_cap", "transition_cap", "seam_time_cap"):
                status = "partial"
            if result["status"] in ("time_cap", "seam_time_cap"):
                break
    except KeyboardInterrupt:
        status = "interrupted"
    except Exception:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
