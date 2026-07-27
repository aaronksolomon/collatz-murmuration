#!/usr/bin/env python3
"""Search bounded positive states for cycles in the exact CTF cap-edge graph."""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from collections.abc import Iterable
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class CapEdge:
    """One exact first-repayment cap edge."""

    kind: str
    ell: int
    dyadic: int
    ternary: int
    source: int
    physical_length: int
    temporal_length: int


def cap_edges(max_ell: int) -> tuple[CapEdge, ...]:
    """Return all three exact cap types through ``max_ell``."""
    if max_ell < 1:
        raise ValueError("max_ell must be positive")
    edges: list[CapEdge] = []
    for ell in range(1, max_ell + 1):
        four = 4**ell
        ternary = 3 ** (ell + 1)
        edges.extend(
            (
                CapEdge("internal", ell, 2 * four, ternary, four - 3**ell, 2 * ell + 1, ell + 1),
                CapEdge("exit_a0", ell, 2 * four, ternary, 2 * four - 3**ell, 2 * ell + 1, ell + 1),
                CapEdge("exit_a1", ell, 4 * four, ternary, 2 * four - 3**ell, 2 * ell + 2, ell + 1),
            )
        )
    return tuple(edges)


def edge_target(x: int, edge: CapEdge) -> int | None:
    """Return the positive integral edge target, if it exists."""
    target, remainder = divmod(edge.ternary * x + edge.source, edge.dyadic)
    return target if remainder == 0 and target > 0 else None


def find_directed_cycle(
    adjacency: dict[int, tuple[tuple[int, CapEdge], ...]],
    *,
    state_bound: int,
) -> tuple[tuple[int, CapEdge], ...] | None:
    """Return one directed cycle, or ``None`` when the finite graph is acyclic."""
    color = bytearray(state_bound + 1)
    active_parent: dict[int, tuple[int, CapEdge]] = {}
    for start in range(1, state_bound + 1):
        if color[start]:
            continue
        color[start] = 1
        stack: list[tuple[int, int]] = [(start, 0)]
        while stack:
            node, edge_index = stack[-1]
            outgoing = adjacency.get(node, ())
            if edge_index >= len(outgoing):
                color[node] = 2
                stack.pop()
                active_parent.pop(node, None)
                continue
            target, edge = outgoing[edge_index]
            stack[-1] = (node, edge_index + 1)
            if color[target] == 0:
                color[target] = 1
                active_parent[target] = (node, edge)
                stack.append((target, 0))
                continue
            if color[target] != 1:
                continue
            reversed_path: list[tuple[int, CapEdge]] = [(node, edge)]
            cursor = node
            while cursor != target:
                parent, parent_edge = active_parent[cursor]
                reversed_path.append((parent, parent_edge))
                cursor = parent
            reversed_path.reverse()
            return tuple(reversed_path)
    return None


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _summary(metadata: dict[str, object]) -> str:
    prefix = Path(str(metadata["edge_path"])).name
    witness = Path(str(metadata["witness_path"])).name
    meta = Path(str(metadata["metadata_path"])).name
    return f"""# CTF First-Return Finite-State Graph

Date: 2026-07-27
Status: {metadata["status"]}

- positive state domain: `1 <= x <= {metadata["state_bound"]}`
- cap depths: `1 <= ell <= {metadata["max_ell"]}`
- exact cap types per depth: `3`
- scanned states: `{metadata["scanned_states"]}`
- retained integral in-domain edges: `{metadata["retained_edges"]}`
- states with outgoing edges: `{metadata["source_states"]}`
- directed cycles: `{metadata["directed_cycles"]}`
- edges: [`{prefix}`]({prefix})
- cycle witnesses: [`{witness}`]({witness})
- metadata: [`{meta}`]({meta})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

Each retained edge is an exact positive integral solution of

```math
A x_{{i+1}}-B x_i=Q
```

for one of the three CTF-R2 cap factorizations. The graph search is exhaustive
on the displayed state and cap-depth box. It does not impose global bridge
legality, cap-residue primitivity, the boundary budget, closest-row grammar,
or states above the displayed bound.
"""


def run_probe(  # noqa: C901
    *,
    state_bound: int,
    max_ell: int,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Build the finite graph, search it for cycles, and stream artifacts."""
    if state_bound < 1:
        raise ValueError("state_bound must be positive")
    if checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("checkpoint and progress intervals must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    edge_path = output_prefix.with_name(output_prefix.name + "_edges.csv")
    witness_path = output_prefix.with_name(output_prefix.name + "_cycles.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (edge_path, witness_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "state_bound": state_bound,
        "max_ell": max_ell,
        "scanned_states": 0,
        "retained_edges": 0,
        "source_states": 0,
        "directed_cycles": 0,
        "edge_path": str(edge_path),
        "witness_path": str(witness_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "command": command,
        "session_name": session_name,
        "started_unix": started,
    }

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary(metadata), encoding="utf-8")

    adjacency: dict[int, tuple[tuple[int, CapEdge], ...]] = {}
    fields = tuple(asdict(cap_edges(1)[0])) + ("x", "y")
    last_progress = started
    checkpoint()
    with edge_path.open("x", newline="", encoding="utf-8") as edge_handle:
        writer = csv.DictWriter(edge_handle, fieldnames=fields)
        writer.writeheader()
        edge_handle.flush()
        available_edges = cap_edges(max_ell)
        for x in range(1, state_bound + 1):
            outgoing: list[tuple[int, CapEdge]] = []
            for edge in available_edges:
                target = edge_target(x, edge)
                if target is None or target > state_bound:
                    continue
                outgoing.append((target, edge))
                writer.writerow({**asdict(edge), "x": x, "y": target})
                metadata["retained_edges"] = int(metadata["retained_edges"]) + 1
            if outgoing:
                adjacency[x] = tuple(outgoing)
            metadata["scanned_states"] = x
            now = time.time()
            if x % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                edge_handle.flush()
                metadata["source_states"] = len(adjacency)
                checkpoint()
                print(
                    f"[graph] states={x}/{state_bound} edges={metadata['retained_edges']} "
                    f"sources={len(adjacency)} elapsed={now - started:.1f}s",
                    flush=True,
                )
                last_progress = now
    metadata["source_states"] = len(adjacency)
    checkpoint()
    print("[cycle-search] starting exact DFS", flush=True)
    cycle = find_directed_cycle(adjacency, state_bound=state_bound)
    with witness_path.open("x", encoding="utf-8") as witness_handle:
        if cycle is not None:
            states = [node for node, _ in cycle]
            payload = {
                "states": states,
                "edges": [asdict(edge) for _, edge in cycle],
                "total_physical_length": sum(edge.physical_length for _, edge in cycle),
                "total_temporal_length": sum(edge.temporal_length for _, edge in cycle),
            }
            witness_handle.write(json.dumps(payload, sort_keys=True) + "\n")
            witness_handle.flush()
            metadata["directed_cycles"] = 1
    metadata["status"] = "complete"
    checkpoint()
    print(
        f"[complete] states={state_bound} edges={metadata['retained_edges']} "
        f"cycles={metadata['directed_cycles']} elapsed={time.time() - started:.1f}s",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-bound", type=int, required=True)
    parser.add_argument("--max-ell", type=int, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=25_000)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_probe(
        state_bound=args.state_bound,
        max_ell=args.max_ell,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
