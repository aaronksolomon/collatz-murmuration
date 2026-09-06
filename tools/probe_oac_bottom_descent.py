#!/usr/bin/env python3
"""Exact small-row falsification probe for ambient OAC bottom descent."""

from __future__ import annotations

import argparse
import csv
import hashlib
import heapq
import json
import math
import os
import shlex
import signal
import sys
import time
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import ideal_from_bridge
from tools.probe_oac_variational_bottom_shapes import (
    enumerate_legal_bridges,
    legal_gap_word,
    lower_mechanical_increments,
    positive_cell_weight,
    row_denominator,
)
from tools.probe_ut_charged_bridge import rooted_numerator

SCHEMA_VERSION = "oac-bc1-v1"
ROW_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "denominator_status",
    "bridges",
    "nonzero_ideals",
    "eligible_ideals",
    "witnessed_ideals",
    "counterexamples",
    "maximum_bottom_count",
    "maximum_exposure_margin",
    "status",
)


@dataclass(frozen=True)
class OutputPaths:
    rows: Path
    ideals: Path
    events: Path
    failures: Path
    checkpoint: Path
    counterexample: Path
    manifest: Path

    def created(self) -> tuple[Path, ...]:
        return (
            self.rows,
            self.ideals,
            self.events,
            self.failures,
            self.checkpoint,
            self.counterexample,
            self.manifest,
        )


@dataclass(frozen=True)
class Row:
    n: int
    u: int
    z: int
    denominator: int


@dataclass(frozen=True)
class SubsetDecision:
    witness_mask: int | None
    witness_mass: int | None
    subset_count: int
    table: tuple[dict[str, object], ...]


STOP_REQUESTED = False


def request_stop(_signum: int, _frame: object) -> None:
    """Request a clean stop at the next ideal boundary."""
    global STOP_REQUESTED
    STOP_REQUESTED = True


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        ideals=prefix.with_name(prefix.name + "-ideals.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        counterexample=prefix.with_name(prefix.name + "-counterexample.json"),
        manifest=prefix.with_name(prefix.name + "-manifest.md"),
    )


def atomic_write(path: Path, payload: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    text = payload if isinstance(payload, str) else json.dumps(payload, indent=2, sort_keys=True) + "\n"
    temporary.write_text(text, encoding="utf-8")
    os.replace(temporary, path)


def append_jsonl(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()
    os.fsync(handle.fileno())


def rows_in_panel(min_u: int, max_u: int) -> tuple[Row, ...]:
    rows = (
        Row(u=u, z=z, n=u + z, denominator=row_denominator(u, z))
        for u in range(min_u, max_u + 1)
        for z in range(1, u)
        if math.gcd(u, z) == 1 and row_denominator(u, z) > 1
    )
    return tuple(sorted(rows, key=lambda row: (row.n, row.u, row.z)))


def exact_prime_status(value: int) -> str:
    if value < 2:
        return "neither"
    if value % 2 == 0:
        return "prime" if value == 2 else "composite"
    for divisor in range(3, math.isqrt(value) + 1, 2):
        if value % divisor == 0:
            return "composite"
    return "prime"


def bridge_from_gaps(gaps: Sequence[int], *, u: int, z: int) -> tuple[int, ...]:
    if len(gaps) != u or sum(gaps) != z:
        raise ValueError("gap composition has the wrong row dimensions")
    increments = lower_mechanical_increments(u, z)
    bridge = [0]
    for phase, gap in enumerate(gaps):
        bridge.append(increments[phase] + bridge[-1] - gap)
    if bridge[-1] != 0 or any(height < 0 for height in bridge):
        raise ArithmeticError("gap inversion did not produce a legal bridge")
    return tuple(bridge)


@cache
def in_semigroup(value: int, u: int, z: int) -> bool:
    if value < 0:
        return False
    return any((value - coefficient * u) % z == 0 for coefficient in range(value // u + 1))


def canonical_coordinates(label: int, *, u: int, z: int) -> tuple[int, int]:
    for b_value in range(1, u):
        shifted = label + b_value * z
        if shifted % u:
            continue
        a_value = z - shifted // u
        if 1 <= a_value < z and a_value * u + b_value * z < u * z:
            return a_value, b_value
    raise ArithmeticError(f"gap label {label} has no canonical coordinate")


def label_mass(label: int, *, u: int, z: int) -> int:
    a_value, b_value = canonical_coordinates(label, u=u, z=z)
    exponent = u + a_value - b_value - 3
    if exponent < 0:
        raise ArithmeticError("normalized positive mass has a negative dyadic exponent")
    return (1 << exponent) * 3 ** (b_value - 1)


def temporal_mass(bridge: Sequence[int], *, u: int, z: int) -> int:
    raw_mass = sum(
        positive_cell_weight(u=u, z=z, phase=phase, cell_height=height)
        for phase in range(1, u)
        for height in range(1, bridge[phase] + 1)
    )
    quotient, remainder = divmod(raw_mass, 24)
    if remainder:
        raise ArithmeticError("temporal mass is not integrally normalized")
    return quotient


def poset_minima(ideal: frozenset[int], *, u: int, z: int) -> tuple[int, ...]:
    return tuple(
        sorted(
            label
            for label in ideal
            if not any(other != label and in_semigroup(label - other, u, z) for other in ideal)
        )
    )


def boundary_minima(bridge: Sequence[int], *, u: int, z: int) -> tuple[int, ...]:
    increments = lower_mechanical_increments(u, z)
    phases = (
        phase
        for phase in range(1, u)
        if bridge[phase] > 0 and (bridge[phase - 1] == 0 or increments[phase - 1] > 0)
    )
    return tuple(sorted((phase * z) % u for phase in phases))


def ambient_bottom_spectrum(*, u: int, z: int) -> tuple[tuple[int, int], ...]:
    return tuple(
        sorted(
            ((label, label_mass(label, u=u, z=z)) for label in range(1, z)),
            key=lambda item: (item[1], item[0]),
        )
    )


def quotient_lower_endpoint(*, u: int, denominator: int) -> int:
    lower = max(1 << 71, (3**u - (1 << u) + denominator - 1) // denominator)
    candidate = lower + ((3 - lower) % 4)
    while candidate % 3 == 0:
        candidate += 4
    if candidate < lower or candidate % 4 != 3 or candidate % 3 == 0:
        raise ArithmeticError("quotient lower endpoint failed its defining sieve")
    return candidate


def decide_subset(
    bottom: Sequence[tuple[int, int]], *, ideal_mass: int, denominator: int
) -> SubsetDecision:
    target = ideal_mass % denominator
    records: list[dict[str, object]] = []
    witness_mask: int | None = None
    witness_mass: int | None = None
    for mask in range(1, 1 << len(bottom)):
        labels = [bottom[index][0] for index in range(len(bottom)) if mask & (1 << index)]
        mass = sum(bottom[index][1] for index in range(len(bottom)) if mask & (1 << index))
        proper = 0 < mass < ideal_mass
        same_class = proper and mass % denominator == target
        records.append(
            {
                "mask": mask,
                "labels": labels,
                "mass": mass,
                "residue": mass % denominator,
                "proper": proper,
                "same_class": same_class,
            }
        )
        if same_class and witness_mask is None:
            witness_mask = mask
            witness_mass = mass
    return SubsetDecision(witness_mask, witness_mass, len(records), tuple(records))


def preflight_row(  # noqa: C901
    row: Row, bridges: Sequence[tuple[int, ...]]
) -> dict[str, object]:
    expected = math.comb(row.n, row.u) // row.n
    if len(bridges) != expected:
        raise ArithmeticError("legal bridge count disagrees with the rational Catalan count")
    spectrum = ambient_bottom_spectrum(u=row.u, z=row.z)
    sorted_masses = [mass for _, mass in spectrum]
    for k_value in range(1, len(sorted_masses) + 1):
        if heapq.nsmallest(k_value, sorted_masses) != sorted_masses[:k_value]:
            raise ArithmeticError("bounded selection disagrees with the full bottom sort")

    full_ideal_mass = sum(
        label_mass(label, u=row.u, z=row.z)
        for label in range(1, row.u * row.z - row.u - row.z + 1)
        if not in_semigroup(label, row.u, row.z)
    )
    zero_bridge = tuple(0 for _ in range(row.u + 1))
    rho_mech = rooted_numerator(zero_bridge, u=row.u, z=row.z)
    if rho_mech != 3**row.u - (1 << row.u) + 4 * full_ideal_mass:
        raise ArithmeticError("mechanical numerator disagrees with the complement-mass identity")
    quotient_lo = quotient_lower_endpoint(u=row.u, denominator=row.denominator)

    nonzero = 0
    for bridge in bridges:
        gaps = legal_gap_word(bridge, lower_mechanical_increments(row.u, row.z))
        if bridge_from_gaps(gaps, u=row.u, z=row.z) != bridge:
            raise ArithmeticError("bridge--gap inversion failed")
        ideal = ideal_from_bridge(row.u, row.z, bridge)
        if len(ideal) != sum(bridge):
            raise ArithmeticError("bridge area disagrees with ideal cardinality")
        if not ideal:
            continue
        nonzero += 1
        temporal = temporal_mass(bridge, u=row.u, z=row.z)
        labelled = sum(label_mass(label, u=row.u, z=row.z) for label in ideal)
        if temporal != labelled:
            raise ArithmeticError("temporal and gap-label masses disagree")
        if poset_minima(ideal, u=row.u, z=row.z) != boundary_minima(bridge, u=row.u, z=row.z):
            raise ArithmeticError("boundary and poset minima disagree")
    return {
        "bridges": len(bridges),
        "nonzero_ideals": nonzero,
        "rho_mech": rho_mech,
        "quotient_lower_endpoint": quotient_lo,
        "bottom_spectrum_sha256": hashlib.sha256(json.dumps(spectrum).encode()).hexdigest(),
    }


def _manifest(state: dict[str, object], paths: OutputPaths, *, command: str, log_path: Path) -> str:
    return "\n".join(
        [
            "# OAC Bottom-Connector Probe 01 — Operational Manifest",
            "",
            f"Status: {state['status']}",
            "",
            f"Disposition: `{state['disposition']}`",
            "",
            f"Command: `{command}`",
            "",
            f"Detached session: `{state['session_name']}`",
            "",
            f"Log: `{log_path}`",
            "",
            f"Domain: all positive coprime rows with {state['min_u']} <= u <= {state['max_u']}.",
            "",
            f"Preflight rows: {state['preflight_rows']}/{state['panel_rows']}; "
            f"searched rows: {state['searched_rows']}; "
            f"ideals: {state['ideals_checked']}; eligible ideals: {state['eligible_ideals']}.",
            "",
            f"Witnessed eligible ideals: {state['witnessed_ideals']}; counterexamples: {state['counterexamples']}.",
            "",
            "Artifacts:",
            "",
            f"- rows: `{paths.rows}`",
            f"- eligible ideals: `{paths.ideals}`",
            f"- events: `{paths.events}`",
            f"- failures: `{paths.failures}`",
            f"- checkpoint: `{paths.checkpoint}`",
            (
                f"- counterexample: `{paths.counterexample}`"
                if paths.counterexample.exists()
                else "- counterexample: none"
            ),
            "",
            "This is an exact finite-domain probe outcome. It does not assert",
            "the ambient implication beyond the declared panel or any",
            "cycle-facing descent theorem.",
            "",
        ]
    )


def run_probe(  # noqa: C901
    *,
    min_u: int,
    max_u: int,
    wall_seconds: float,
    heartbeat_seconds: float,
    prefix: Path,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO,
) -> dict[str, object]:
    global STOP_REQUESTED
    STOP_REQUESTED = False
    if not (3 <= min_u <= max_u) or wall_seconds <= 0 or heartbeat_seconds <= 0:
        raise ValueError("invalid panel or resource limits")
    paths = output_paths(prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    existing = [path for path in paths.created() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")

    panel = rows_in_panel(min_u, max_u)
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "disposition": "pending",
        "session_name": session_name,
        "min_u": min_u,
        "max_u": max_u,
        "panel_rows": len(panel),
        "preflight_rows": 0,
        "searched_rows": 0,
        "ideals_checked": 0,
        "eligible_ideals": 0,
        "witnessed_ideals": 0,
        "counterexamples": 0,
    }
    started = time.monotonic()
    last_heartbeat = started
    bridge_cache: dict[Row, tuple[tuple[int, ...], ...]] = {}

    signal.signal(signal.SIGINT, request_stop)
    signal.signal(signal.SIGTERM, request_stop)
    atomic_write(paths.checkpoint, state)
    with (
        paths.rows.open("w", newline="", encoding="utf-8") as rows_handle,
        paths.ideals.open("w", encoding="utf-8") as ideals_handle,
        paths.events.open("w", encoding="utf-8") as events_handle,
        paths.failures.open("w", encoding="utf-8") as failures_handle,
    ):
        writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
        writer.writeheader()
        rows_handle.flush()
        print(f"[start] rows={len(panel)} u=[{min_u},{max_u}]", file=out, flush=True)
        try:
            for row_index, row in enumerate(panel, start=1):
                bridges = tuple(enumerate_legal_bridges(row.u, row.z))
                bridge_cache[row] = bridges
                audit = preflight_row(row, bridges)
                state["preflight_rows"] = row_index
                append_jsonl(
                    events_handle,
                    {"event": "preflight_row", "row_index": row_index, **row.__dict__, **audit},
                )
                atomic_write(paths.checkpoint, state)
                print(
                    f"[preflight] row={row_index}/{len(panel)} "
                    f"(n,u,z)=({row.n},{row.u},{row.z}) bridges={len(bridges)}",
                    file=out,
                    flush=True,
                )
                if STOP_REQUESTED or time.monotonic() - started >= wall_seconds:
                    state["status"] = "partial"
                    state["disposition"] = "BC1-U"
                    break

            if state["disposition"] == "pending":
                append_jsonl(events_handle, {"event": "preflight_complete", "rows": len(panel)})
                for row_index, row in enumerate(panel, start=1):
                    row_eligible = 0
                    row_witnessed = 0
                    row_counterexamples = 0
                    maximum_bottom = 0
                    maximum_margin: int | None = None
                    bridges = sorted(bridge_cache[row], key=lambda bridge: (sum(bridge), max(bridge), bridge))
                    row_nonzero = 0
                    for bridge in bridges:
                        if STOP_REQUESTED or time.monotonic() - started >= wall_seconds:
                            state["status"] = "partial"
                            state["disposition"] = "BC1-U"
                            break
                        ideal = ideal_from_bridge(row.u, row.z, bridge)
                        if not ideal:
                            continue
                        row_nonzero += 1
                        state["ideals_checked"] = int(state["ideals_checked"]) + 1
                        minima = poset_minima(ideal, u=row.u, z=row.z)
                        bottom = tuple((label, label_mass(label, u=row.u, z=row.z)) for label in minima)
                        ideal_mass = sum(label_mass(label, u=row.u, z=row.z) for label in ideal)
                        bottom_count = len(bottom)
                        maximum_bottom = max(maximum_bottom, bottom_count)
                        exposure = ideal_mass - min(mass for _, mass in bottom)
                        margin = exposure - row.denominator
                        maximum_margin = margin if maximum_margin is None else max(maximum_margin, margin)
                        if bottom_count < 3 or exposure < row.denominator:
                            continue
                        row_eligible += 1
                        state["eligible_ideals"] = int(state["eligible_ideals"]) + 1
                        decision = decide_subset(bottom, ideal_mass=ideal_mass, denominator=row.denominator)
                        record = {
                            "schema_version": SCHEMA_VERSION,
                            "row_index": row_index,
                            **row.__dict__,
                            "bridge": bridge,
                            "ideal": sorted(ideal),
                            "ideal_mass": ideal_mass,
                            "bottom": bottom,
                            "bottom_count": bottom_count,
                            "exposure": exposure,
                            "exposure_margin": margin,
                            "target_residue": ideal_mass % row.denominator,
                            "subset_count": decision.subset_count,
                            "witness_mask": decision.witness_mask,
                            "witness_mass": decision.witness_mass,
                        }
                        append_jsonl(ideals_handle, record)
                        if decision.witness_mask is not None:
                            row_witnessed += 1
                            state["witnessed_ideals"] = int(state["witnessed_ideals"]) + 1
                        else:
                            row_counterexamples = 1
                            state["counterexamples"] = 1
                            state["status"] = "complete"
                            state["disposition"] = "BC1-X"
                            atomic_write(paths.counterexample, {**record, "proper_subset_table": decision.table})
                            print(
                                f"[counterexample] row=({row.n},{row.u},{row.z}) "
                                f"area={len(ideal)} bottoms={bottom_count} margin={margin}",
                                file=out,
                                flush=True,
                            )
                            break
                        atomic_write(paths.checkpoint, state)
                        now = time.monotonic()
                        if now - last_heartbeat >= heartbeat_seconds:
                            print(
                                f"[heartbeat] row={row_index}/{len(panel)} "
                                f"ideals={state['ideals_checked']} eligible={state['eligible_ideals']}",
                                file=out,
                                flush=True,
                            )
                            last_heartbeat = now

                    writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "row_index": row_index,
                            **row.__dict__,
                            "denominator_status": exact_prime_status(row.denominator),
                            "bridges": len(bridges),
                            "nonzero_ideals": row_nonzero,
                            "eligible_ideals": row_eligible,
                            "witnessed_ideals": row_witnessed,
                            "counterexamples": row_counterexamples,
                            "maximum_bottom_count": maximum_bottom,
                            "maximum_exposure_margin": "" if maximum_margin is None else maximum_margin,
                            "status": (
                                state["disposition"]
                                if row_counterexamples or state["disposition"] == "BC1-U"
                                else "complete"
                            ),
                        }
                    )
                    rows_handle.flush()
                    os.fsync(rows_handle.fileno())
                    state["searched_rows"] = row_index
                    atomic_write(paths.checkpoint, state)
                    print(
                        f"[row] {row_index}/{len(panel)} (n,u,z)=({row.n},{row.u},{row.z}) "
                        f"eligible={row_eligible} witnessed={row_witnessed}",
                        file=out,
                        flush=True,
                    )
                    if state["disposition"] != "pending":
                        break

            if state["disposition"] == "pending":
                state["status"] = "complete"
                state["disposition"] = "BC1-S" if int(state["eligible_ideals"]) else "BC1-N"
        except Exception as error:
            state["status"] = "failed"
            state["disposition"] = "BC1-A"
            append_jsonl(failures_handle, {"event": "failure", "type": type(error).__name__, "message": str(error)})
            atomic_write(paths.checkpoint, state)
            atomic_write(paths.manifest, _manifest(state, paths, command=command, log_path=log_path))
            raise

    state["elapsed_seconds"] = time.monotonic() - started
    atomic_write(paths.checkpoint, state)
    atomic_write(paths.manifest, _manifest(state, paths, command=command, log_path=log_path))
    print(
        f"[complete] status={state['status']} disposition={state['disposition']} "
        f"elapsed={state['elapsed_seconds']:.3f}s",
        file=out,
        flush=True,
    )
    return state


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-u", type=int, default=3)
    parser.add_argument("--max-u", type=int, default=10)
    parser.add_argument("--wall-seconds", type=float, default=300.0)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--prefix", type=Path, required=True)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    command = shlex.join(sys.argv)
    run_probe(
        min_u=args.min_u,
        max_u=args.max_u,
        wall_seconds=args.wall_seconds,
        heartbeat_seconds=args.heartbeat_seconds,
        prefix=args.prefix,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
        out=sys.stdout,
    )


if __name__ == "__main__":
    main()
