#!/usr/bin/env python3
"""Compute exact target contrasts after profilewise EIS-R34 centering."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import resource
import sys
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_eis_overlap import decode_word, root_multipliers

SCHEMA_VERSION = 1
PANELS = ("fixed-k8", "fixed-k12", "scaled-q50")
LABEL_COUNT = 8
SAMPLES_PER_ROW = 4000
CHECKPOINT_EVERY = 100
HEARTBEAT_SECONDS = 3.0
WALL_CEILING_SECONDS = 30 * 60
RSS_CEILING_BYTES = 4 * 1024**3
EXPECTED_HASHES = {
    "source_profiles": "c55b5005172fbdd4c5d62622af0e494971532f0deb59faae213ff0cfbc9b9395",
    "profiles": "aa5b7c7a65bccdc7980a97c8b909f66cbeacb5d3a8669cd8493b1010bf86d1c3",
    "labels": "50b8e5d15028136812936c853a57be904c37b30d2707482dda7967dd5cc43058",
    "rows": "5955977d9409821e6a2189e3399937c6721554d1ba4b52986004db6650f8a5c2",
}


@dataclass(frozen=True)
class InputPaths:
    source_profiles: Path
    profiles: Path
    labels: Path
    rows: Path


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    cells: Path
    witnesses: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return self.profiles, self.cells, self.witnesses, self.events, self.checkpoint, self.summary


def input_paths(smallball_prefix: Path, overlap_prefix: Path) -> InputPaths:
    return InputPaths(
        source_profiles=smallball_prefix.with_name(smallball_prefix.name + "-profiles.csv"),
        profiles=overlap_prefix.with_name(overlap_prefix.name + "-profiles.jsonl"),
        labels=overlap_prefix.with_name(overlap_prefix.name + "-labels.jsonl"),
        rows=overlap_prefix.with_name(overlap_prefix.name + "-rows.jsonl"),
    )


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.jsonl"),
        cells=prefix.with_name(prefix.name + "-cells.jsonl"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def floor_sum(count: int, modulus: int, multiplier: int, offset: int) -> int:
    """Return sum floor((multiplier*i+offset)/modulus), 0 <= i < count."""
    if count < 0 or modulus <= 0 or multiplier < 0 or offset < 0:
        raise ValueError("floor_sum requires nonnegative inputs and positive modulus")
    answer = 0
    while True:
        if multiplier >= modulus:
            answer += (count - 1) * count * (multiplier // modulus) // 2
            multiplier %= modulus
        if offset >= modulus:
            answer += count * (offset // modulus)
            offset %= modulus
        maximum = multiplier * count + offset
        if maximum < modulus:
            return answer
        count = maximum // modulus
        offset = maximum % modulus
        multiplier, modulus = modulus, multiplier


def count_mod_less(count: int, modulus: int, multiplier: int, offset: int, bound: int) -> int:
    """Count i with (multiplier*i+offset) mod modulus < bound."""
    if not 0 <= bound <= modulus:
        raise ValueError("modular bound is outside [0, modulus]")
    if bound == 0:
        return 0
    if bound == modulus:
        return count
    multiplier %= modulus
    offset %= modulus
    at_least = floor_sum(count, modulus, multiplier, offset + modulus - bound) - floor_sum(
        count, modulus, multiplier, offset
    )
    return count - at_least


def arc_overlap(ell: int, ones: int, determinant: int, radius: int) -> tuple[int, bool]:
    """Return exact ArcOv and whether the EIS-R34 no-wrap inequality holds."""
    if not (1 <= ell and 0 <= ones <= ell and 0 <= radius < determinant // 2 + 1):
        raise ValueError("invalid arc-overlap parameters")
    power_three = 3**ones
    power_two = 2**ell
    no_wrap = (power_three + power_two) * radius < determinant
    multiplier = power_three * pow(power_two, -1, determinant) % determinant
    count = 2 * radius + 1
    offset = (-radius * multiplier) % determinant
    low = count_mod_less(count, determinant, multiplier, offset, radius + 1)
    high = count - count_mod_less(count, determinant, multiplier, offset, determinant - radius)
    overlap = low + high
    if no_wrap:
        expected = 2 * (radius // max(power_two, power_three)) + 1
        if overlap != expected:
            raise ArithmeticError("no-wrap overlap formula mismatch")
    return overlap, no_wrap


def _ceil_div(value: int, divisor: int) -> int:
    return -((-value) // divisor)


def wrapped_witness(
    ell: int, ones: int, determinant: int, radius: int
) -> tuple[int, int, int] | None:
    """Return the first minimal-|m| bounded nonzero wrapped solution."""
    power_three = 3**ones
    power_two = 2**ell
    maximum_m = (power_three + power_two) * radius // determinant
    inverse = pow(power_three, -1, power_two)
    for absolute_m in range(1, maximum_m + 1):
        for m in (-absolute_m, absolute_m):
            x0 = (m * determinant * inverse) % power_two
            y0 = (power_three * x0 - m * determinant) // power_two
            lower = max(_ceil_div(-radius - x0, power_two), _ceil_div(-radius - y0, power_three))
            upper = min((radius - x0) // power_two, (radius - y0) // power_three)
            if lower <= upper:
                parameter = min(max(0, lower), upper)
                x = x0 + power_two * parameter
                y = y0 + power_three * parameter
                if power_three * x - power_two * y != m * determinant:
                    raise ArithmeticError("wrapped witness identity failed")
                return m, x, y
    return None


def arc_census(bits: Sequence[int]) -> Counter[tuple[int, int]]:
    prefix = [0]
    for bit in bits:
        prefix.append(prefix[-1] + bit)
    census: Counter[tuple[int, int]] = Counter()
    for left in range(len(bits) - 1):
        for right in range(left + 1, len(bits)):
            census[(right - left, prefix[right] - prefix[left])] += 1
    if sum(census.values()) != len(bits) * (len(bits) - 1) // 2:
        raise ArithmeticError("arc census did not contain every root pair")
    return census


def witness_record(
    *,
    source: dict[str, str],
    label_row: dict[str, object],
    panel_index: int,
    label_index: int,
    coordinate: str,
    direction: str,
    hit_record: dict[str, object],
) -> dict[str, object]:
    n = int(source["n"])
    determinant = int(label_row["D"])
    panel = dict(label_row["panels"][panel_index])
    radius = int(panel["radius"])
    bits = decode_word(source["word_hex"], n)
    if hashlib.sha256(source["word_hex"].encode()).hexdigest() != source["word_sha256"]:
        raise ArithmeticError("source word digest mismatch")
    multipliers = root_multipliers(bits, determinant)
    census = arc_census(bits)
    arc_rows = []
    kernel_numerator = 0
    first_wrapped = None
    for (ell, ones), multiplicity in sorted(census.items()):
        overlap, no_wrap = arc_overlap(ell, ones, determinant, radius)
        kernel_numerator += multiplicity * overlap
        wrapped = None if no_wrap else wrapped_witness(ell, ones, determinant, radius)
        if wrapped is not None and first_wrapped is None:
            first_wrapped = {"ell": ell, "v": ones, "m": wrapped[0], "x": wrapped[1], "y": wrapped[2]}
        arc_rows.append(
            {
                "ell": ell,
                "v": ones,
                "multiplicity": multiplicity,
                "arc_overlap": overlap,
                "no_wrap": int(no_wrap),
            }
        )
    hits = list(hit_record["covariant_hits"])
    zero_hits = int(hits[panel_index])
    control_hits = int(hits[label_index * len(PANELS) + panel_index])
    return {
        "schema_version": SCHEMA_VERSION,
        "row_index": int(source["row_index"]),
        "sample_index": int(source["sample_index"]),
        "n": n,
        "u": int(source["u"]),
        "D": determinant,
        "panel": panel["name"],
        "radius": radius,
        "label_index": label_index,
        "label": int(label_row["topology_labels"][label_index]["label"]),
        "coordinate": coordinate,
        "direction": direction,
        "word_hex": source["word_hex"],
        "word_sha256": source["word_sha256"],
        "root_multipliers": multipliers,
        "root_nbr_spec": "union_j RotMul_j(w)^(-1) Ball_D(R)",
        "arc_census": arc_rows,
        "arc_kernel_numerator": kernel_numerator,
        "arc_kernel_denominator": determinant,
        "zero_hits": zero_hits,
        "control_hits": control_hits,
        "self_delta_control_minus_zero": int(control_hits > 0) - int(zero_hits > 0),
        "pair_delta_control_minus_zero": math.comb(control_hits, 2) - math.comb(zero_hits, 2),
        "first_wrapped_equation": first_wrapped,
        "wrapped_contribution_present": int(first_wrapped is not None),
    }


def append_json(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()


def load_jsonl(path: Path) -> list[dict[str, object]]:
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle]


def max_rss_bytes() -> int:
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return int(value if sys.platform == "darwin" else value * 1024)


def write_checkpoint(path: Path, state: dict[str, object], handles: Iterable[TextIO] = ()) -> None:
    for handle in handles:
        handle.flush()
    state["updated_at"] = time.time()
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def summary_text(state: dict[str, object], paths: OutputPaths) -> str:
    return f"""# EIS Arc-Conditioned Residual 01 — Operational Manifest

Status: {state['status']}

- termination: `{state['termination']}`
- rows completed: `{state['rows_completed']}`/`6`
- profiles processed: `{state['profiles_processed']}`/`24000`
- cells: `{state['cells']}`/`18`
- surviving cells: `{state['surviving_cells']}`
- absorbed cells: `{state['absorbed_cells']}`
- witnesses: `{state['witnesses']}`
- repeated survivors: `{state['repeated_survivors']}`
- maximum RSS bytes: `{state['max_rss_bytes']}`
- session: `{state['session_name']}`
- command: `{state['command']}`
- log: `{state['log_path']}`

## Artifacts

- exact profile contrasts: `{paths.profiles}`
- row/panel cells: `{paths.cells}`
- reconstructed survivors: `{paths.witnesses}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`

## Scope

Deterministic exact contrast reuse of the six RT-1 discovery rows. The
profile-specific EIS-R34 baselines cancel before aggregation. No held-out row,
new radius, asymptotic inference, or cycle-exclusion claim is included.
"""


def _extreme(deltas: Sequence[int]) -> str:
    if all(value > 0 for value in deltas):
        return "unique_low"
    if all(value < 0 for value in deltas):
        return "unique_high"
    return "absorbed"


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    smallball_prefix: Path,
    overlap_prefix: Path,
    output_prefix: Path,
    session_name: str,
    log_path: Path,
    command: str,
    checkpoint_every: int = CHECKPOINT_EVERY,
    heartbeat_seconds: float = HEARTBEAT_SECONDS,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    inputs = input_paths(smallball_prefix, overlap_prefix)
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    identities = {name: sha256_file(getattr(inputs, name)) for name in EXPECTED_HASHES}
    if identities != EXPECTED_HASHES:
        raise ArithmeticError(f"input identity mismatch: {identities}")
    label_rows = load_jsonl(inputs.labels)
    predecessor_rows = load_jsonl(inputs.rows)
    if len(label_rows) != 6 or len(predecessor_rows) != 6:
        raise ArithmeticError("stored row count mismatch")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "termination": "running",
        "rows_completed": 0,
        "profiles_processed": 0,
        "cells": 0,
        "surviving_cells": 0,
        "absorbed_cells": 0,
        "witnesses": 0,
        "repeated_survivors": [],
        "max_rss_bytes": 0,
        "session_name": session_name,
        "command": command,
        "log_path": str(log_path),
        "input_hashes": identities,
    }
    cells: list[dict[str, object]] = []
    started = time.monotonic()
    last_heartbeat = started
    with (
        inputs.source_profiles.open(newline="", encoding="utf-8") as source_handle,
        inputs.profiles.open(encoding="utf-8") as profile_handle,
        paths.profiles.open("x", encoding="utf-8") as output_handle,
        paths.cells.open("x", encoding="utf-8") as cell_handle,
        paths.witnesses.open("x", encoding="utf-8") as witness_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
    ):
        source_reader = csv.DictReader(source_handle)
        try:
            append_json(event_handle, {"event": "start", "time": time.time(), "command": command})
            write_checkpoint(paths.checkpoint, state)
            for row_offset, (label_row, predecessor_row) in enumerate(
                zip(label_rows, predecessor_rows), start=1
            ):
                if int(label_row["row_index"]) != row_offset or int(predecessor_row["row_index"]) != row_offset:
                    raise ArithmeticError("row order mismatch")
                totals_self = [[0] * LABEL_COUNT for _ in PANELS]
                totals_pair = [[0] * LABEL_COUNT for _ in PANELS]
                candidates: dict[tuple[int, int, str, int], tuple[dict[str, str], dict[str, object]]] = {}
                for sample in range(1, SAMPLES_PER_ROW + 1):
                    if time.monotonic() - started >= WALL_CEILING_SECONDS:
                        raise TimeoutError("wall ceiling reached")
                    if max_rss_bytes() >= RSS_CEILING_BYTES:
                        raise MemoryError("RSS ceiling reached")
                    source = next(source_reader)
                    hit_record = json.loads(next(profile_handle))
                    if (
                        int(source["row_index"]) != row_offset
                        or int(source["sample_index"]) != sample
                        or int(hit_record["row_index"]) != row_offset
                        or int(hit_record["sample_index"]) != sample
                        or source["word_sha256"] != hit_record["word_sha256"]
                    ):
                        raise ArithmeticError("profile source reconciliation failed")
                    hits = [int(value) for value in hit_record["covariant_hits"]]
                    if len(hits) != LABEL_COUNT * len(PANELS):
                        raise ArithmeticError("covariant hit vector length mismatch")
                    panel_rows = []
                    for panel_index, panel in enumerate(PANELS):
                        zero_hits = hits[panel_index]
                        self_deltas = []
                        pair_deltas = []
                        for label_index in range(1, LABEL_COUNT):
                            control_hits = hits[label_index * len(PANELS) + panel_index]
                            self_delta = int(control_hits > 0) - int(zero_hits > 0)
                            pair_delta = math.comb(control_hits, 2) - math.comb(zero_hits, 2)
                            self_deltas.append(self_delta)
                            pair_deltas.append(pair_delta)
                            totals_self[panel_index][label_index] += self_delta
                            totals_pair[panel_index][label_index] += pair_delta
                            for coordinate, value in (("self", self_delta), ("pair", pair_delta)):
                                if value:
                                    direction = 1 if value > 0 else -1
                                    candidates.setdefault(
                                        (panel_index, label_index, coordinate, direction),
                                        (source, hit_record),
                                    )
                        panel_rows.append(
                            {
                                "panel": panel,
                                "self_delta_control_minus_zero": self_deltas,
                                "pair_delta_control_minus_zero": pair_deltas,
                            }
                        )
                    append_json(
                        output_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "row_index": row_offset,
                            "sample_index": sample,
                            "n": int(source["n"]),
                            "u": int(source["u"]),
                            "word_sha256": source["word_sha256"],
                            "panels": panel_rows,
                        },
                    )
                    state["profiles_processed"] = int(state["profiles_processed"]) + 1
                    now = time.monotonic()
                    if sample % checkpoint_every == 0:
                        state["max_rss_bytes"] = max(int(state["max_rss_bytes"]), max_rss_bytes())
                        write_checkpoint(paths.checkpoint, state, (output_handle, event_handle))
                    if now - last_heartbeat >= heartbeat_seconds:
                        print(
                            f"[heartbeat] row={row_offset}/6 sample={sample}/4000 "
                            f"profiles={state['profiles_processed']}",
                            file=out,
                            flush=True,
                        )
                        last_heartbeat = now
                for panel_index, panel in enumerate(PANELS):
                    self_deltas = totals_self[panel_index][1:]
                    pair_deltas = totals_pair[panel_index][1:]
                    self_status = _extreme(self_deltas)
                    pair_status = _extreme(pair_deltas)
                    surviving = self_status != "absorbed" or pair_status != "absorbed"
                    cell = {
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_offset,
                        "n": int(label_row["n"]),
                        "u": int(label_row["u"]),
                        "D": int(label_row["D"]),
                        "panel": panel,
                        "radius": int(label_row["panels"][panel_index]["radius"]),
                        "self_deltas": self_deltas,
                        "pair_deltas": pair_deltas,
                        "self_status": self_status,
                        "pair_status": pair_status,
                        "disposition": "surviving_residual" if surviving else "covariant_absorption",
                    }
                    append_json(cell_handle, cell)
                    cells.append(cell)
                    state["cells"] = int(state["cells"]) + 1
                    key_statuses = (("self", self_status), ("pair", pair_status))
                    if surviving:
                        state["surviving_cells"] = int(state["surviving_cells"]) + 1
                        for coordinate, status in key_statuses:
                            if status == "absorbed":
                                continue
                            direction = 1 if status == "unique_low" else -1
                            label_index = next(
                                index
                                for index, value in enumerate(
                                    self_deltas if coordinate == "self" else pair_deltas, start=1
                                )
                                if (value > 0) == (direction > 0)
                            )
                            source, hit_record = candidates[(panel_index, label_index, coordinate, direction)]
                            witness = witness_record(
                                source=source,
                                label_row=label_row,
                                panel_index=panel_index,
                                label_index=label_index,
                                coordinate=coordinate,
                                direction=status,
                                hit_record=hit_record,
                            )
                            append_json(witness_handle, witness)
                            state["witnesses"] = int(state["witnesses"]) + 1
                    else:
                        state["absorbed_cells"] = int(state["absorbed_cells"]) + 1
                state["rows_completed"] = row_offset
                state["max_rss_bytes"] = max(int(state["max_rss_bytes"]), max_rss_bytes())
                append_json(event_handle, {"event": "row_complete", "time": time.time(), "row": row_offset})
                write_checkpoint(paths.checkpoint, state, (output_handle, cell_handle, witness_handle, event_handle))
                print(
                    f"[row-complete] row={row_offset}/6 profiles={state['profiles_processed']} "
                    f"survivors={state['surviving_cells']}",
                    file=out,
                    flush=True,
                )
            if next(source_reader, None) is not None or next(profile_handle, None) is not None:
                raise ArithmeticError("unexpected trailing profile records")
            repeated = []
            for panel in PANELS:
                for coordinate in ("self", "pair"):
                    for direction in ("unique_low", "unique_high"):
                        rows = [
                            int(cell["row_index"])
                            for cell in cells
                            if cell["panel"] == panel and cell[f"{coordinate}_status"] == direction
                        ]
                        for start in range(1, 5):
                            sequence = [start, start + 1, start + 2]
                            if all(row in rows for row in sequence):
                                repeated.append(
                                    {
                                        "panel": panel,
                                        "coordinate": coordinate,
                                        "direction": direction,
                                        "rows": sequence,
                                    }
                                )
            state["repeated_survivors"] = repeated
            state["status"] = "complete"
            state["termination"] = (
                "all_cells_covariantly_absorbed"
                if state["surviving_cells"] == 0
                else "stored_profile_residual_survived"
            )
            append_json(event_handle, {"event": "complete", "time": time.time(), **state})
            write_checkpoint(paths.checkpoint, state, (output_handle, cell_handle, witness_handle, event_handle))
        except BaseException as error:
            state["status"] = "partial" if state["profiles_processed"] else "failed"
            state["termination"] = type(error).__name__
            append_json(event_handle, {"event": "failure", "time": time.time(), "error": repr(error)})
            write_checkpoint(paths.checkpoint, state, (output_handle, cell_handle, witness_handle, event_handle))
            raise
    paths.summary.write_text(summary_text(state, paths), encoding="utf-8")
    print(
        f"[complete] termination={state['termination']} cells={state['cells']} "
        f"survivors={state['surviving_cells']} witnesses={state['witnesses']}",
        file=out,
        flush=True,
    )
    return state


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smallball-prefix", type=Path, required=True)
    parser.add_argument("--overlap-prefix", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", default="eis_arcres_01")
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", default="tools/probe_eis_arc_residual.py")
    parser.add_argument("--checkpoint-every", type=int, default=CHECKPOINT_EVERY)
    parser.add_argument("--heartbeat-seconds", type=float, default=HEARTBEAT_SECONDS)
    args = parser.parse_args()
    run_probe(
        smallball_prefix=args.smallball_prefix,
        overlap_prefix=args.overlap_prefix,
        output_prefix=args.output_prefix,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
    )


if __name__ == "__main__":
    main()
