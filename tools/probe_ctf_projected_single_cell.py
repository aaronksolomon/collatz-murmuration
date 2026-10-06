#!/usr/bin/env python3
"""Exhaust projected-zero one-cell controls on declared CTF rows."""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import signal
import sys
import time
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402

SCHEMA_VERSION = "ctf-projected-single-cell-v1"


@dataclass(frozen=True)
class RowSpec:
    """One coprime positive-D row and a declared proper divisor."""

    n: int
    u: int
    modulus: int

    @property
    def z(self) -> int:
        return self.n - self.u

    @property
    def denominator(self) -> int:
        return (1 << self.n) - 3**self.u


@dataclass(frozen=True)
class DefectArc:
    """One positive-gap arc in the CTF-R19 contraction."""

    root: int
    height: int
    distance: int
    dyadic: int
    ternary: int
    source: int

    @property
    def budget(self) -> int:
        return self.height + self.distance


@dataclass(frozen=True)
class OutputPaths:
    records: Path
    hits: Path
    shortest_arcs: Path
    witnesses: Path
    events: Path
    checkpoint: Path
    metadata: Path
    summary: Path
    failures: Path


class ProbeInterrupted(InterruptedError):
    """Raised after a handled termination signal."""


def parse_rows(value: str) -> tuple[RowSpec, ...]:
    """Parse comma-separated ``n:u:q`` row specifications."""
    rows: list[RowSpec] = []
    for item in value.split(","):
        parts = item.split(":")
        if len(parts) != 3:
            raise argparse.ArgumentTypeError(f"invalid row {item!r}; expected n:u:q")
        rows.append(RowSpec(*(int(part) for part in parts)))
    if not rows:
        raise argparse.ArgumentTypeError("at least one row is required")
    return tuple(rows)


def validate_row(row: RowSpec) -> None:
    """Validate the declared CTF row and quotient modulus."""
    if not (0 < row.z < row.u) or math.gcd(row.n, row.u) != 1:
        raise ValueError(f"row {(row.n, row.u)} is outside the coprime binary strip")
    if row.denominator <= 1:
        raise ValueError(f"row {(row.n, row.u)} does not have D > 1")
    if not 1 < row.modulus < row.denominator or row.denominator % row.modulus:
        raise ValueError("modulus must be a proper nontrivial divisor of D")


def one_cell_bridge(u: int, phase: int) -> tuple[int, ...]:
    """Return the endpoint-displayed area-one profile at ``phase``."""
    if not 1 <= phase < u:
        raise ValueError("one-cell phase must be internal")
    bridge = [0] * (u + 1)
    bridge[phase] = 1
    return tuple(bridge)


def gap_word(bridge: Sequence[int], increments: Sequence[int]) -> tuple[int, ...]:
    """Reconstruct and validate the legal temporal gap word."""
    if len(bridge) != len(increments) + 1 or bridge[0] or bridge[-1]:
        raise ValueError("bridge and increment dimensions are incompatible")
    gaps = tuple(increment + bridge[index] - bridge[index + 1] for index, increment in enumerate(increments))
    if any(gap < 0 for gap in gaps):
        raise ValueError("bridge is not legal on the declared clock")
    return gaps


def defect_arcs(gaps: Sequence[int]) -> tuple[DefectArc, ...]:
    """Return the exact cyclic defect arcs of a nonzero gap word."""
    roots = tuple(index for index, gap in enumerate(gaps) if gap > 0)
    if not roots:
        raise ValueError("defect contraction requires a positive gap")
    u = len(gaps)
    arcs: list[DefectArc] = []
    for index, root in enumerate(roots):
        next_root = roots[(index + 1) % len(roots)]
        distance = (next_root - root) % u or u
        height = gaps[root]
        arcs.append(
            DefectArc(
                root=root,
                height=height,
                distance=distance,
                dyadic=1 << (height + distance),
                ternary=3**distance,
                source=3 ** (distance - 1) * ((1 << height) - 1),
            )
        )
    return tuple(arcs)


def compose_arcs(arcs: Sequence[DefectArc]) -> tuple[int, int, int]:
    """Compose arcs in temporal order as ``A*x_next-B*x=Q``."""
    dyadic = 1
    ternary = 1
    source = 0
    for arc in arcs:
        source = arc.ternary * source + dyadic * arc.source
        dyadic *= arc.dyadic
        ternary *= arc.ternary
    return dyadic, ternary, source


def complement_prediction(arcs: Sequence[DefectArc], index: int, modulus: int) -> int:
    """Return the complement-predicted residue for one defect source."""
    if not 0 <= index < len(arcs) or modulus <= 1:
        raise ValueError("invalid arc index or modulus")
    arc = arcs[index]
    complement = (*arcs[index + 1 :], *arcs[:index])
    complement_dyadic, _, complement_source = compose_arcs(complement)
    return (-pow(complement_dyadic, -1, modulus) * arc.ternary * complement_source) % modulus


def analyze_one_cell(row: RowSpec, phase: int) -> dict[str, object]:
    """Build the exact projected-obstruction record for one legal cell."""
    validate_row(row)
    increments = mechanical_increments(row.u, row.z)
    if increments[phase - 1] != 1:
        raise ValueError("the declared cell is not addable above the zero ideal")
    bridge = one_cell_bridge(row.u, phase)
    gaps = gap_word(bridge, increments)
    if sum(gaps) != row.z:
        raise ArithmeticError("one-cell edit changed the gap budget")
    weights = mechanical_weights(row.u, row.z)
    zero_residue = sum(weights) % row.modulus
    cap_residue = weights[phase] % row.modulus
    full_residue = (2 * sum(weights) - weights[phase]) % row.modulus
    rank = sum(gap > 0 for gap in gaps)
    arcs = defect_arcs(gaps)
    shortest_budget = min(arc.budget for arc in arcs)
    shortest_indices = tuple(index for index, arc in enumerate(arcs) if arc.budget == shortest_budget)
    exact_shortest = sum(
        arc.source < row.modulus and complement_prediction(arcs, index, row.modulus) == arc.source
        for index, arc in enumerate(arcs)
        if arc.budget == shortest_budget
    )
    projected_zero = full_residue == 0
    cap_primitive = cap_residue != 0
    inclusion_minimal = projected_zero and zero_residue != 0
    return {
        "schema_version": SCHEMA_VERSION,
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "denominator": row.denominator,
        "modulus": row.modulus,
        "complementary_modulus": row.denominator // row.modulus,
        "phase": phase,
        "bridge": json.dumps(bridge, separators=(",", ":")),
        "gaps": json.dumps(gaps, separators=(",", ":")),
        "generator_rank": rank,
        "ideal_area": 1,
        "zero_residue": zero_residue,
        "cap_residue": cap_residue,
        "full_residue": full_residue,
        "projected_zero": int(projected_zero),
        "q_cap_primitive": int(cap_primitive),
        "inclusion_minimal_qzero": int(inclusion_minimal),
        "shortest_budget": shortest_budget,
        "shortest_arc_count": len(shortest_indices),
        "shortest_exact_least_count": exact_shortest,
    }


def _paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        records=prefix.with_name(prefix.name + "_records.csv"),
        hits=prefix.with_name(prefix.name + "_hits.csv"),
        shortest_arcs=prefix.with_name(prefix.name + "_shortest_arcs.csv"),
        witnesses=prefix.with_name(prefix.name + "_witnesses.jsonl"),
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
        failures=prefix.with_name(prefix.name + "_failures.jsonl"),
    )


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def _write_text_atomic(path: Path, content: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("x", encoding="utf-8") as handle:
        handle.write(content)
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def _summary(metadata: dict[str, object], paths: OutputPaths) -> str:
    return f"""# CTF projected one-cell rank controls

Status: {metadata["status"]}

- declared rows: `{metadata["rows"]}`
- legal one-cell profiles scanned: `{metadata["profiles_scanned"]}`
- inclusion-minimal projected-zero hits: `{metadata["minimal_projected_hits"]}`
- hits with generator rank at least 41: `{metadata["rank_at_least_41_hits"]}`
- maximum hit rank: `{metadata["maximum_hit_rank"]}`
- shortest arcs checked on hits: `{metadata["shortest_arcs_checked"]}`
- shortest exact least-residue identities: `{metadata["shortest_exact_least"]}`
- elapsed seconds: `{float(metadata["elapsed_seconds"]):.3f}`

## Artifacts

- all one-cell records: [`{paths.records.name}`]({paths.records.name})
- projected atom hits: [`{paths.hits.name}`]({paths.hits.name})
- shortest defect arcs: [`{paths.shortest_arcs.name}`]({paths.shortest_arcs.name})
- selected witnesses: [`{paths.witnesses.name}`]({paths.witnesses.name})
- metadata: [`{paths.metadata.name}`]({paths.metadata.name})
- checkpoint: [`{paths.checkpoint.name}`]({paths.checkpoint.name})
- events: [`{paths.events.name}`]({paths.events.name})
- failures: [`{paths.failures.name}`]({paths.failures.name})
- log: `{metadata["log_path"]}`
- detached session: `{metadata["session_name"]}`
- command: `{metadata["command"]}`

## Boundary

This is an exact finite falsification control in a proper quotient of the
full obstruction group. A projected-zero profile need not have an integral
repayment over the integers. The findings therefore do not test or falsify
full-modulus CTF-C2. They test whether semimodule rank, ideal minimality,
cap-primitivity, or shortest-source exactness alone can force a bounded-rank
atom after projection.
"""


def _durable_flush(handles: Sequence[object]) -> None:
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    rows: tuple[RowSpec, ...],
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Exhaust the legal area-one profiles on every declared row."""
    if checkpoint_every < 1 or not 0 < progress_seconds <= 3:
        raise ValueError("checkpoint interval must be positive and progress seconds must be in (0, 3]")
    for row in rows:
        validate_row(row)

    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = _paths(output_prefix)
    for path in vars(paths).values():
        for candidate in (path, path.with_suffix(path.suffix + ".tmp")):
            if candidate.exists():
                raise FileExistsError(f"refusing to overwrite {candidate}")

    started = time.time()
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "rows": [[row.n, row.u, row.modulus] for row in rows],
        "profiles_scanned": 0,
        "minimal_projected_hits": 0,
        "rank_at_least_41_hits": 0,
        "maximum_hit_rank": 0,
        "shortest_arcs_checked": 0,
        "shortest_exact_least": 0,
        "by_row": {},
        "started_unix": started,
        "elapsed_seconds": 0.0,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
    }

    interrupted_signal: int | None = None

    def handle_signal(signum: int, _frame: object) -> None:
        nonlocal interrupted_signal
        interrupted_signal = signum

    prior_handlers = {signum: signal.signal(signum, handle_signal) for signum in (signal.SIGINT, signal.SIGTERM)}

    record_fields = (
        "schema_version",
        "n",
        "u",
        "z",
        "denominator",
        "modulus",
        "complementary_modulus",
        "phase",
        "bridge",
        "gaps",
        "generator_rank",
        "ideal_area",
        "zero_residue",
        "cap_residue",
        "full_residue",
        "projected_zero",
        "q_cap_primitive",
        "inclusion_minimal_qzero",
        "shortest_budget",
        "shortest_arc_count",
        "shortest_exact_least_count",
    )
    arc_fields = (
        "schema_version",
        "n",
        "u",
        "z",
        "modulus",
        "phase",
        "generator_rank",
        "arc_root",
        "height",
        "distance",
        "budget",
        "source",
        "predicted_residue",
        "source_below_modulus",
        "exact_least_residue",
    )

    def checkpoint(handles: Sequence[object], events_handle, event: str) -> None:
        metadata["elapsed_seconds"] = time.time() - started
        _durable_flush(handles)
        events_handle.write(
            json.dumps(
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": event,
                    "profiles_scanned": metadata["profiles_scanned"],
                    "minimal_projected_hits": metadata["minimal_projected_hits"],
                    "unix_time": time.time(),
                },
                separators=(",", ":"),
            )
            + "\n"
        )
        events_handle.flush()
        os.fsync(events_handle.fileno())
        _write_json_atomic(paths.checkpoint, metadata)
        _write_json_atomic(paths.metadata, metadata)
        _write_text_atomic(paths.summary, _summary(metadata, paths))

    try:
        with (
            paths.records.open("x", newline="", encoding="utf-8") as records_handle,
            paths.hits.open("x", newline="", encoding="utf-8") as hits_handle,
            paths.shortest_arcs.open("x", newline="", encoding="utf-8") as arcs_handle,
            paths.witnesses.open("x", encoding="utf-8") as witnesses_handle,
            paths.events.open("x", encoding="utf-8") as events_handle,
            paths.failures.open("x", encoding="utf-8") as failures_handle,
        ):
            records_writer = csv.DictWriter(records_handle, fieldnames=record_fields)
            hits_writer = csv.DictWriter(hits_handle, fieldnames=record_fields)
            arcs_writer = csv.DictWriter(arcs_handle, fieldnames=arc_fields)
            records_writer.writeheader()
            hits_writer.writeheader()
            arcs_writer.writeheader()
            output_handles = (
                records_handle,
                hits_handle,
                arcs_handle,
                witnesses_handle,
                failures_handle,
            )
            checkpoint(output_handles, events_handle, "started")
            last_progress = started
            try:
                for row in rows:
                    increments = mechanical_increments(row.u, row.z)
                    row_scanned = 0
                    row_hits = 0
                    for phase in range(1, row.u):
                        if interrupted_signal is not None:
                            raise ProbeInterrupted(f"received signal {interrupted_signal}")
                        if increments[phase - 1] != 1:
                            continue
                        record = analyze_one_cell(row, phase)
                        records_writer.writerow(record)
                        row_scanned += 1
                        metadata["profiles_scanned"] = int(metadata["profiles_scanned"]) + 1
                        if record["inclusion_minimal_qzero"]:
                            hits_writer.writerow(record)
                            row_hits += 1
                            metadata["minimal_projected_hits"] = int(metadata["minimal_projected_hits"]) + 1
                            rank = int(record["generator_rank"])
                            metadata["rank_at_least_41_hits"] = int(metadata["rank_at_least_41_hits"]) + int(rank >= 41)
                            metadata["maximum_hit_rank"] = max(int(metadata["maximum_hit_rank"]), rank)
                            bridge = json.loads(str(record["bridge"]))
                            gaps = json.loads(str(record["gaps"]))
                            arcs = defect_arcs(gaps)
                            shortest_budget = int(record["shortest_budget"])
                            for index, arc in enumerate(arcs):
                                if arc.budget != shortest_budget:
                                    continue
                                predicted = complement_prediction(arcs, index, row.modulus)
                                exact = arc.source < row.modulus and predicted == arc.source
                                arcs_writer.writerow(
                                    {
                                        "schema_version": SCHEMA_VERSION,
                                        "n": row.n,
                                        "u": row.u,
                                        "z": row.z,
                                        "modulus": row.modulus,
                                        "phase": phase,
                                        "generator_rank": rank,
                                        "arc_root": arc.root,
                                        "height": arc.height,
                                        "distance": arc.distance,
                                        "budget": arc.budget,
                                        "source": arc.source,
                                        "predicted_residue": predicted,
                                        "source_below_modulus": int(arc.source < row.modulus),
                                        "exact_least_residue": int(exact),
                                    }
                                )
                                metadata["shortest_arcs_checked"] = int(metadata["shortest_arcs_checked"]) + 1
                                metadata["shortest_exact_least"] = int(metadata["shortest_exact_least"]) + int(exact)
                            witnesses_handle.write(
                                json.dumps(
                                    {
                                        "schema_version": SCHEMA_VERSION,
                                        "n": row.n,
                                        "u": row.u,
                                        "z": row.z,
                                        "modulus": row.modulus,
                                        "phase": phase,
                                        "bridge": bridge,
                                        "gaps": gaps,
                                        "generator_rank": rank,
                                        "zero_residue": record["zero_residue"],
                                        "cap_residue": record["cap_residue"],
                                        "full_residue": record["full_residue"],
                                    },
                                    separators=(",", ":"),
                                )
                                + "\n"
                            )

                        now = time.time()
                        scanned = int(metadata["profiles_scanned"])
                        if scanned % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                            checkpoint(output_handles, events_handle, "checkpoint")
                            print(
                                f"[one-cell] row=({row.n},{row.u};q={row.modulus}) "
                                f"scanned={scanned} hits={metadata['minimal_projected_hits']} "
                                f"elapsed={now - started:.2f}s",
                                flush=True,
                            )
                            last_progress = now
                    metadata["by_row"] = {
                        **dict(metadata["by_row"]),
                        f"{row.n},{row.u},{row.modulus}": {
                            "profiles_scanned": row_scanned,
                            "minimal_projected_hits": row_hits,
                        },
                    }
                    checkpoint(output_handles, events_handle, "row_complete")
                    print(
                        f"[row] ({row.n},{row.u};q={row.modulus}) profiles={row_scanned} hits={row_hits}",
                        flush=True,
                    )
            except BaseException as error:
                metadata["status"] = (
                    "interrupted / partial" if isinstance(error, ProbeInterrupted) else "failed / partial"
                )
                failures_handle.write(
                    json.dumps(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "error_type": type(error).__name__,
                            "error": str(error),
                            "profiles_scanned": metadata["profiles_scanned"],
                            "unix_time": time.time(),
                        },
                        separators=(",", ":"),
                    )
                    + "\n"
                )
                checkpoint(output_handles, events_handle, "stopped")
                raise
            metadata["status"] = "complete"
            checkpoint(output_handles, events_handle, "complete")
    finally:
        for signum, handler in prior_handlers.items():
            signal.signal(signum, handler)

    print(
        f"[complete] profiles={metadata['profiles_scanned']} hits={metadata['minimal_projected_hits']} "
        f"rank>=41={metadata['rank_at_least_41_hits']} elapsed={time.time() - started:.2f}s",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=parse_rows, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=10)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_probe(
        rows=args.rows,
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
