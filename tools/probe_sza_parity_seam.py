#!/usr/bin/env python3
"""Attach exact APS seam certificates to emitted SZA parity survivors."""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import sys
import time
from collections.abc import Sequence
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_global_minimax import all_transfer_characters
from tools.probe_aps_top_mask_parity_atlas import parity_quantizer
from tools.probe_aps_unit_seam_two_phase_join import _nint
from tools.probe_oac_variational_bottom_shapes import (
    legal_gap_word,
    lower_mechanical_increments,
)
from tools.probe_sza_legal_spectrum import mechanical_weights, rooted_loss
from tools.probe_sza_residual_tower import apply_transfer, canonical_tower

OBJECT_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "source_ordinal",
    "bridge",
    "height",
    "top_mask",
    "top_set",
    "child_bridge",
    "terminal_residual",
    "terminal_boundary_word",
    "boundary_binary_word",
    "boundary_components",
    "boundary_bridge_legal",
    "boundary_contained_in_parent",
    "boundary_top_overlap",
    "snap_residual",
    "parity_residual",
    "aps_mismatch",
    "aps_mismatch_rank",
    "aps_mismatch_alphabet",
    "aps_mismatch_centered",
    "rooted_loss_target_hit",
    "maximum_zero_corridor",
    "primary_local_seam_word",
    "primary_seam_charge",
    "primary_cokernel_order",
    "primary_proper_zero_subsums",
)

CORRIDOR_FIELDS = (
    "n",
    "u",
    "source_ordinal",
    "corridor_index",
    "start",
    "end",
    "length",
    "binary_mass",
    "seam_start",
    "seam_length",
    "local_seam_word",
    "seam_charge",
    "cokernel_order",
    "aps_r24_binary_bound",
    "aps_r24_ternary_bound",
    "proper_zero_subsum_count",
    "minimum_proper_zero_subsum_size",
)


def interval_phases(start: int, length: int, size: int) -> tuple[int, ...]:
    """Return a directed cyclic interval by start and length."""
    return tuple((start + offset) % size for offset in range(length))


def interval_theta(
    values: Sequence[int], increments: Sequence[int], *, start: int, length: int
) -> tuple[int, tuple[tuple[int, int], ...]]:
    """Return ``Theta_I`` and its supported phase terms exactly."""
    phases = interval_phases(start, length, len(values))
    terms: list[tuple[int, int]] = []
    total = 0
    for offset, phase in enumerate(phases):
        coefficient = 1
        for earlier in phases[:offset]:
            coefficient *= 1 << (increments[earlier] + 1)
        coefficient *= 3 ** (length - offset - 1)
        term = coefficient * values[phase]
        total += term
        if term:
            terms.append((phase, term))
    return total, tuple(terms)


def maximal_zero_corridors(values: Sequence[int]) -> tuple[tuple[int, int, int], ...]:
    """Return maximal nonempty cyclic zero intervals as ``(start,end,length)``."""
    size = len(values)
    support = tuple(index for index, value in enumerate(values) if value)
    if not support:
        return ((0, 0, size),)
    corridors = []
    for index, phase in enumerate(support):
        next_phase = support[(index + 1) % len(support)]
        start = (phase + 1) % size
        length = (next_phase - start) % size
        if length:
            corridors.append((start, next_phase, length))
    return tuple(corridors)


def proper_zero_subsums(terms: Sequence[tuple[int, int]]) -> tuple[int, int | None]:
    """Count nonempty proper exact zero subsums of supported terms."""
    count = len(terms)
    if count > 20:
        raise ValueError("proper-zero-subsum classifier exceeds exact subset limit")
    matches = 0
    minimum: int | None = None
    for subset in range(1, (1 << count) - 1):
        if sum(terms[index][1] for index in range(count) if subset & (1 << index)) != 0:
            continue
        matches += 1
        subset_size = subset.bit_count()
        minimum = subset_size if minimum is None else min(minimum, subset_size)
    return matches, minimum


def binary_boundary_word(values: Sequence[int]) -> tuple[int, ...] | None:
    """Solve ``values[t] = b[t] - b[t+1]`` with rooted bit ``b[0]=0``."""
    word = [0]
    for phase in range(len(values) - 1):
        word.append(word[-1] - values[phase])
    if values[-1] != word[-1] - word[0] or any(value not in (0, 1) for value in word):
        return None
    return tuple(word)


def cyclic_component_count(bits: Sequence[int]) -> int:
    """Count cyclic one-components in a binary word."""
    if not any(bits):
        return 0
    if all(bits):
        return 1
    return sum(bits[index] == 1 and bits[index - 1] == 0 for index in range(len(bits)))


def snap_data(
    child: Sequence[int], increments: Sequence[int], denominator: int
) -> tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]:
    """Return snap shadow, residual, and centered-error numerators."""
    height = max(child)
    source = tuple(1 << (height - child[phase]) for phase in range(len(increments)))
    characters = all_transfer_characters(source, increments, denominator)
    shadow = tuple(_nint(value, denominator) for value in characters)
    residual = tuple(value - source[phase] for phase, value in enumerate(apply_transfer(shadow, increments)))
    error = tuple(denominator * shadow[phase] - characters[phase] for phase in range(len(increments)))
    if any(2 * abs(value) >= denominator for value in error):
        raise ArithmeticError("snap error escaped its centered cell")
    return shadow, residual, error


def corridor_records(
    mismatch: Sequence[int],
    *,
    n: int,
    u: int,
    ordinal: int,
    increments: Sequence[int],
    denominator: int,
) -> list[dict[str, object]]:
    """Return checked APS-R20/R23/R24 records for all maximal zero corridors."""
    characters = all_transfer_characters(mismatch, increments, denominator)
    output = []
    for corridor_index, (start, end, length) in enumerate(maximal_zero_corridors(mismatch), start=1):
        binary_mass = sum(increments[phase] + 1 for phase in interval_phases(start, length, u))
        left_divisor = 1 << binary_mass
        right_divisor = 3**length
        left_charge, left_remainder = divmod(characters[start], left_divisor)
        right_charge, right_remainder = divmod(characters[end], right_divisor)
        if left_remainder or right_remainder or left_charge != right_charge:
            raise ArithmeticError("APS zero-corridor endpoint factorization failed")
        seam_start = end
        seam_length = u - length
        theta, terms = interval_theta(mismatch, increments, start=seam_start, length=seam_length)
        if theta != left_charge:
            raise ArithmeticError("complementary seam contraction disagrees with seam charge")
        zero_count, minimum_zero = proper_zero_subsums(terms)
        local_word = tuple(mismatch[phase] for phase in interval_phases(seam_start, seam_length, u))
        output.append(
            {
                "n": n,
                "u": u,
                "source_ordinal": ordinal,
                "corridor_index": corridor_index,
                "start": start,
                "end": end,
                "length": length,
                "binary_mass": binary_mass,
                "seam_start": seam_start,
                "seam_length": seam_length,
                "local_seam_word": json.dumps(local_word, separators=(",", ":")),
                "seam_charge": left_charge,
                "cokernel_order": denominator // math.gcd(denominator, left_charge),
                "aps_r24_binary_bound": int(abs(left_charge) * left_divisor < denominator),
                "aps_r24_ternary_bound": int(abs(left_charge) * right_divisor < denominator),
                "proper_zero_subsum_count": zero_count,
                "minimum_proper_zero_subsum_size": "" if minimum_zero is None else minimum_zero,
            }
        )
    return output


def classify_record(record: dict[str, str]) -> tuple[dict[str, object], list[dict[str, object]]]:
    """Classify one streamed depth-one tower survivor exactly."""
    n, u, z = int(record["n"]), int(record["u"]), int(record["z"])
    denominator = int(record["denominator"])
    ordinal = int(record["ordinal"])
    bridge = tuple(json.loads(record["bridge"]))
    increments = lower_mechanical_increments(u, z)
    legal_gap_word(bridge, increments)
    tower = canonical_tower(bridge, increments=increments, denominator=denominator)
    terminal = tower.levels[-1].residual
    if terminal != tuple(json.loads(record["terminal_residual"])):
        raise ArithmeticError("recomputed terminal residual disagrees with input")
    if any(value % 2 for value in terminal):
        raise ArithmeticError("input is not a depth-one parity survivor")
    boundary = tuple(value // 2 for value in terminal)
    boundary_word = binary_boundary_word(boundary)
    height = tower.height
    top_mask = tuple(int(bridge[phase] == height) for phase in range(u))
    top_set = tuple(phase for phase, value in enumerate(top_mask) if value)
    child = tuple(min(bridge[phase], height - 1) for phase in range(u))
    legal_gap_word(child + (0,), increments)
    snap_shadow, snap_residual, _snap_error = snap_data(child, increments, denominator)
    alpha_numerators, parity_state, parity_residual = parity_quantizer(top_mask, increments, denominator)
    if any(abs(denominator * parity_state[phase] - alpha_numerators[phase]) >= denominator for phase in range(u)):
        raise ArithmeticError("parity residual escaped its centered cell")
    mismatch = tuple(snap_residual[phase] - parity_residual[phase] for phase in range(u))
    pseudo_parent = tuple(2 * snap_shadow[phase] - parity_state[phase] for phase in range(u))
    parent_source = tuple(1 << (height - bridge[phase]) for phase in range(u))
    if apply_transfer(pseudo_parent, increments) != tuple(
        parent_source[phase] + 2 * mismatch[phase] for phase in range(u)
    ):
        raise ArithmeticError("APS-R23 coupled pseudo-parent identity failed")
    weights = mechanical_weights(u, z)
    target_hit = rooted_loss(bridge, weights) % denominator == sum(weights) % denominator
    if (not any(mismatch)) != target_hit:
        raise ArithmeticError("APS mismatch closure and rooted-loss target disagree")
    mismatch_characters = all_transfer_characters(mismatch, increments, denominator)
    centered = all(abs(value) < denominator for value in mismatch_characters)
    corridors = corridor_records(
        mismatch,
        n=n,
        u=u,
        ordinal=ordinal,
        increments=increments,
        denominator=denominator,
    )
    primary = max(corridors, key=lambda item: (int(item["length"]), -int(item["seam_length"]))) if corridors else None
    boundary_legal = False
    if boundary_word is not None:
        try:
            legal_gap_word(boundary_word + (0,), increments)
            boundary_legal = True
        except ValueError:
            pass
    object_record: dict[str, object] = {
        "n": n,
        "u": u,
        "z": z,
        "denominator": denominator,
        "source_ordinal": ordinal,
        "bridge": json.dumps(bridge, separators=(",", ":")),
        "height": height,
        "top_mask": json.dumps(top_mask, separators=(",", ":")),
        "top_set": json.dumps(top_set, separators=(",", ":")),
        "child_bridge": json.dumps(child, separators=(",", ":")),
        "terminal_residual": json.dumps(terminal, separators=(",", ":")),
        "terminal_boundary_word": json.dumps(boundary, separators=(",", ":")),
        "boundary_binary_word": "" if boundary_word is None else json.dumps(boundary_word, separators=(",", ":")),
        "boundary_components": "" if boundary_word is None else cyclic_component_count(boundary_word),
        "boundary_bridge_legal": int(boundary_legal),
        "boundary_contained_in_parent": int(
            boundary_word is not None and all(boundary_word[phase] <= bridge[phase] for phase in range(u))
        ),
        "boundary_top_overlap": ""
        if boundary_word is None
        else sum(boundary_word[phase] and top_mask[phase] for phase in range(u)),
        "snap_residual": json.dumps(snap_residual, separators=(",", ":")),
        "parity_residual": json.dumps(parity_residual, separators=(",", ":")),
        "aps_mismatch": json.dumps(mismatch, separators=(",", ":")),
        "aps_mismatch_rank": sum(value != 0 for value in mismatch),
        "aps_mismatch_alphabet": json.dumps(sorted(set(mismatch)), separators=(",", ":")),
        "aps_mismatch_centered": int(centered),
        "rooted_loss_target_hit": int(target_hit),
        "maximum_zero_corridor": "" if primary is None else primary["length"],
        "primary_local_seam_word": "" if primary is None else primary["local_seam_word"],
        "primary_seam_charge": "" if primary is None else primary["seam_charge"],
        "primary_cokernel_order": "" if primary is None else primary["cokernel_order"],
        "primary_proper_zero_subsums": "" if primary is None else primary["proper_zero_subsum_count"],
    }
    return object_record, corridors


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _write_summary(path: Path, metadata: dict[str, object]) -> None:
    status = "complete" if metadata["status"] == "complete" else "running / partial"
    path.write_text(
        "\n".join(
            [
                "# SZA Parity-Survivor Seam Classification",
                "",
                f"Date: {metadata['date']}  ",
                f"Status: {status}",
                "",
                f"- input: `{metadata['input_path']}`",
                f"- input records scanned: `{metadata['input_records']}`",
                f"- classified survivors: `{metadata['classified_survivors']}`",
                f"- object records: `{metadata['object_path']}`",
                f"- corridor records: `{metadata['corridor_path']}`",
                f"- events: `{metadata['events_path']}`",
                f"- checkpoint: `{metadata['checkpoint_path']}`",
                f"- log: `{metadata['log_path']}`",
                f"- command: `{metadata['command']}`",
                f"- detached session: `{metadata['session_name']}`",
                "",
                "This is a bounded exact classifier of emitted exceptions, not",
                "a seam theorem or positive-cycle exclusion.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


def _checkpoint(metadata: dict[str, object], summary_path: Path, checkpoint_path: Path) -> None:
    metadata["updated_unix"] = time.time()
    _write_json_atomic(checkpoint_path, metadata)
    _write_summary(summary_path, metadata)


def run_probe(  # noqa: C901, PLR0913
    *,
    input_path: Path,
    output_prefix: Path,
    expected_count: int,
    heartbeat_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None = None,
) -> dict[str, object]:
    """Run the streamed exact parity-survivor seam classification."""
    object_path = output_prefix.with_name(output_prefix.name + "_objects.csv")
    corridor_path = output_prefix.with_name(output_prefix.name + "_corridors.csv")
    events_path = output_prefix.with_name(output_prefix.name + "_events.jsonl")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (object_path, corridor_path, events_path, checkpoint_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite existing output: {path}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    metadata: dict[str, object] = {
        "date": time.strftime("%Y-%m-%d"),
        "status": "running",
        "input_path": str(input_path),
        "input_records": 0,
        "classified_survivors": 0,
        "object_path": str(object_path),
        "corridor_path": str(corridor_path),
        "events_path": str(events_path),
        "checkpoint_path": str(checkpoint_path),
        "log_path": str(log_path),
        "command": command,
        "session_name": session_name,
        "started_unix": time.time(),
    }
    _checkpoint(metadata, summary_path, checkpoint_path)
    with (
        input_path.open(newline="", encoding="utf-8") as input_handle,
        object_path.open("w", newline="", encoding="utf-8") as object_handle,
        corridor_path.open("w", newline="", encoding="utf-8") as corridor_handle,
        events_path.open("w", encoding="utf-8") as event_handle,
    ):
        object_writer = csv.DictWriter(object_handle, fieldnames=OBJECT_FIELDS)
        corridor_writer = csv.DictWriter(corridor_handle, fieldnames=CORRIDOR_FIELDS)
        object_writer.writeheader()
        corridor_writer.writeheader()
        object_handle.flush()
        corridor_handle.flush()
        last_heartbeat = time.time()
        for raw in csv.DictReader(input_handle):
            metadata["input_records"] = int(metadata["input_records"]) + 1
            if int(raw["dyadic_survival_depth"]) == 1:
                classified, corridors = classify_record(raw)
                object_writer.writerow(classified)
                object_handle.flush()
                for corridor in corridors:
                    corridor_writer.writerow(corridor)
                corridor_handle.flush()
                event_handle.write(json.dumps({"event": "classified_survivor", **classified}) + "\n")
                event_handle.flush()
                metadata["classified_survivors"] = int(metadata["classified_survivors"]) + 1
                _checkpoint(metadata, summary_path, checkpoint_path)
                if out is not None:
                    print(
                        f"[progress] row=({classified['n']},{classified['u']}) "
                        f"ordinal={classified['source_ordinal']} mismatch_rank={classified['aps_mismatch_rank']} "
                        f"corridor={classified['maximum_zero_corridor']}",
                        file=out,
                        flush=True,
                    )
            if time.time() - last_heartbeat >= heartbeat_seconds:
                _checkpoint(metadata, summary_path, checkpoint_path)
                if out is not None:
                    print(f"[heartbeat] scanned={metadata['input_records']}", file=out, flush=True)
                last_heartbeat = time.time()
        if int(metadata["classified_survivors"]) != expected_count:
            raise ArithmeticError("classified survivor count disagrees with the frozen population")
    metadata["status"] = "complete"
    metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
    _checkpoint(metadata, summary_path, checkpoint_path)
    if out is not None:
        print(
            f"[complete] scanned={metadata['input_records']} classified={metadata['classified_survivors']}",
            file=out,
            flush=True,
        )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--expected-count", type=int, default=3)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", required=True)
    return parser


def main() -> None:
    args = _parser().parse_args()
    run_probe(
        input_path=args.input,
        output_prefix=args.output_prefix,
        expected_count=args.expected_count,
        heartbeat_seconds=args.heartbeat_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
        out=sys.stdout,
    )


if __name__ == "__main__":
    main()
