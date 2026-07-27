#!/usr/bin/env python3
"""Build a finite graph from exact entrance-to-entrance CTF arc types."""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_ctf_cap_towers import parse_rows  # noqa: E402
from tools.probe_ctf_first_return_graph import find_directed_cycle  # noqa: E402
from tools.probe_rt_reduced_code_fibers import legal_bridges  # noqa: E402


@dataclass(frozen=True)
class FullArc:
    """One contracted top-entrance-to-top-entrance source."""

    dyadic: int
    ternary: int
    source: int
    temporal_length: int
    physical_length: int


def full_arcs(bridge: tuple[int, ...], *, n: int, u: int) -> tuple[FullArc, ...]:
    """Return every exact CTF-R3 arc of one nonzero legal bridge."""
    if len(bridge) != u + 1 or bridge[0] != 0 or bridge[-1] != 0:
        raise ValueError("bridge has incompatible endpoints or dimension")
    height = max(bridge)
    if height == 0:
        return ()
    increments = mechanical_increments(u, n - u)
    top = tuple(int(level == height) for level in bridge[:-1])
    source = tuple(
        ((1 << (height - level)) + top[index]) // 2 + top[index] - (1 << increments[index]) * top[(index + 1) % u]
        for index, level in enumerate(bridge[:-1])
    )
    entrances = tuple(index for index in range(u) if not top[index] and top[(index + 1) % u])
    arcs: list[FullArc] = []
    for entrance_index, start in enumerate(entrances):
        stop = entrances[(entrance_index + 1) % len(entrances)]
        interval: list[int] = []
        phase = start
        while phase != stop or not interval:
            interval.append(phase)
            phase = (phase + 1) % u
        dyadic = 1
        ternary = 1
        residual = 0
        for phase in interval:
            residual = 3 * residual + dyadic * source[phase]
            dyadic *= 1 << (increments[phase] + 1)
            ternary *= 3
        if residual <= 0:
            raise ArithmeticError("CTF-R3 arc residual is not positive")
        arcs.append(
            FullArc(
                dyadic,
                ternary,
                residual,
                len(interval),
                sum(increments[phase] + 1 for phase in interval),
            )
        )
    return tuple(arcs)


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def run_probe(  # noqa: C901, PLR0915
    *,
    rows: tuple[tuple[int, int], ...],
    max_height: int,
    state_bound: int,
    output_prefix: Path,
    checkpoint_every: int,
    session_name: str,
    log_path: Path,
) -> dict[str, object]:
    """Catalog exact full arcs, form their bounded graph, and search cycles."""
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    catalog_path = output_prefix.with_name(output_prefix.name + "_catalog.csv")
    edge_path = output_prefix.with_name(output_prefix.name + "_edges.csv")
    cycle_path = output_prefix.with_name(output_prefix.name + "_cycles.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (catalog_path, edge_path, cycle_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "rows": [list(row) for row in rows],
        "max_height": max_height,
        "state_bound": state_bound,
        "legal_bridges": 0,
        "arc_occurrences": 0,
        "distinct_arc_types": 0,
        "graph_edges": 0,
        "source_states": 0,
        "directed_cycles": 0,
        "catalog_path": str(catalog_path),
        "edge_path": str(edge_path),
        "cycle_path": str(cycle_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "command": " ".join(sys.argv),
        "session_name": session_name,
        "started_unix": started,
    }

    def summary() -> str:
        return f"""# CTF Full First-Return Arc Graph

Date: 2026-07-27
Status: {metadata["status"]}

- legal bridges: `{metadata["legal_bridges"]}`
- full-arc occurrences: `{metadata["arc_occurrences"]}`
- distinct full-arc types: `{metadata["distinct_arc_types"]}`
- positive state domain: `1 <= x <= {state_bound}`
- retained graph edges: `{metadata["graph_edges"]}`
- source states: `{metadata["source_states"]}`
- directed cycles: `{metadata["directed_cycles"]}`
- catalog: [`{catalog_path.name}`]({catalog_path.name})
- graph edges: [`{edge_path.name}`]({edge_path.name})
- metadata: [`{metadata_path.name}`]({metadata_path.name})
- log: [`{log_path.name}`]({log_path.name})
- command: `{metadata["command"]}`
- detached session: `{session_name}`

The arc catalog is exhaustive for the displayed legal-bridge languages.
The finite graph freely combines catalogued arc types, so it is a relaxation
of rowwise bridge assembly. It claims nothing above the state bound.
"""

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(summary(), encoding="utf-8")

    arc_types: set[FullArc] = set()
    fields = tuple(asdict(FullArc(1, 1, 1, 1, 1)))
    checkpoint()
    with catalog_path.open("x", newline="", encoding="utf-8") as catalog_handle:
        writer = csv.DictWriter(catalog_handle, fieldnames=fields)
        writer.writeheader()
        for n, u in rows:
            for bridge in legal_bridges(n, u, height=max_height):
                if max(bridge) == 0:
                    continue
                metadata["legal_bridges"] = int(metadata["legal_bridges"]) + 1
                for arc in full_arcs(bridge, n=n, u=u):
                    metadata["arc_occurrences"] = int(metadata["arc_occurrences"]) + 1
                    if arc not in arc_types:
                        arc_types.add(arc)
                        writer.writerow(asdict(arc))
                count = int(metadata["legal_bridges"])
                if count % checkpoint_every == 0:
                    catalog_handle.flush()
                    metadata["distinct_arc_types"] = len(arc_types)
                    checkpoint()
                    print(
                        f"[catalog] bridges={count} occurrences={metadata['arc_occurrences']} "
                        f"types={len(arc_types)} elapsed={time.time() - started:.1f}s",
                        flush=True,
                    )
    metadata["distinct_arc_types"] = len(arc_types)
    checkpoint()

    adjacency: dict[int, tuple[tuple[int, FullArc], ...]] = {}
    pending: dict[int, list[tuple[int, FullArc]]] = {}
    with edge_path.open("x", newline="", encoding="utf-8") as edge_handle:
        writer = csv.DictWriter(edge_handle, fieldnames=("x", "y", *fields))
        writer.writeheader()
        for type_index, arc in enumerate(arc_types, start=1):
            residue = (-arc.source * pow(arc.ternary, -1, arc.dyadic)) % arc.dyadic
            first = residue or arc.dyadic
            for x in range(first, state_bound + 1, arc.dyadic):
                y = (arc.ternary * x + arc.source) // arc.dyadic
                if y > state_bound:
                    continue
                pending.setdefault(x, []).append((y, arc))
                writer.writerow({"x": x, "y": y, **asdict(arc)})
                metadata["graph_edges"] = int(metadata["graph_edges"]) + 1
            if type_index % checkpoint_every == 0:
                edge_handle.flush()
                checkpoint()
                print(
                    f"[graph] types={type_index}/{len(arc_types)} edges={metadata['graph_edges']} "
                    f"elapsed={time.time() - started:.1f}s",
                    flush=True,
                )
    adjacency = {source: tuple(edges) for source, edges in pending.items()}
    metadata["source_states"] = len(adjacency)
    checkpoint()
    print("[cycle-search] starting exact DFS", flush=True)
    cycle = find_directed_cycle(adjacency, state_bound=state_bound)
    with cycle_path.open("x", encoding="utf-8") as cycle_handle:
        if cycle is not None:
            cycle_handle.write(
                json.dumps(
                    {
                        "states": [node for node, _ in cycle],
                        "arcs": [asdict(arc) for _, arc in cycle],
                    },
                    sort_keys=True,
                )
                + "\n"
            )
            metadata["directed_cycles"] = 1
    metadata["status"] = "complete"
    checkpoint()
    print(
        f"[complete] types={len(arc_types)} edges={metadata['graph_edges']} "
        f"cycles={metadata['directed_cycles']} elapsed={time.time() - started:.1f}s",
        flush=True,
    )
    return metadata


def main() -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=parse_rows, required=True)
    parser.add_argument("--max-height", type=int, required=True)
    parser.add_argument("--state-bound", type=int, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=10_000)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    args = parser.parse_args()
    run_probe(
        rows=args.rows,
        max_height=args.max_height,
        state_bound=args.state_bound,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        log_path=args.log_path,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
