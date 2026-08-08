#!/usr/bin/env python3
"""Exhaust the cycle-facing APS top-mask parity quantizer atlas.

For every rooted legal binary mask ``e`` on each selected coprime row, compute
the APS-R18 parity projection and residual

    s = Pi_e(A^-1 e),        q_par = (A s - e) / 2.

Every proper union of positive-state components is tested exactly for binary
neutrality modulo the transfer lattice.  The scan is adversarial: exact
neutral masks, proper neutral unions, connected positive states, maximal
component counts, long source gaps, and low residual ranks are streamed as
events while every accepted mask is appended to CSV.

The exhaustive subset scan is intentionally bounded by
``--maximum-union-components``.  A row is rejected rather than silently
sampled if a mask exceeds that bound.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import Iterator, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_global_minimax import all_transfer_characters
from tools.probe_aps_pseudocycles import nearest_integer, transfer_character
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments, row_denominator

MASK_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "mask_index",
    "top_mask",
    "top_support",
    "top_support_size",
    "top_component_count",
    "parity_state",
    "positive_state_component_count",
    "state_positive_everywhere",
    "longest_state_zero_run",
    "parity_residual",
    "parity_residual_support_size",
    "parity_source_support_size",
    "longest_parity_source_zero_run",
    "entrance_walls",
    "exit_walls",
    "full_binary_neutral",
    "proper_component_unions_tested",
    "proper_neutral_component_unions",
    "minimum_proper_neutral_support",
    "maximum_proper_neutral_zero_run",
    "minimum_proper_neutral_mask",
    "top_atomic",
]

ROW_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "legal_binary_masks",
    "processed_masks",
    "full_binary_neutral_masks",
    "masks_with_proper_neutral_union",
    "top_atomic_masks",
    "positive_everywhere_masks",
    "maximum_positive_state_components",
    "maximum_parity_source_zero_run",
    "minimum_nonzero_parity_residual_rank",
    "minimum_full_neutral_support",
    "minimum_proper_neutral_support",
]


def cycle_facing_rows(min_u: int, max_u: int) -> tuple[tuple[int, int, int], ...]:
    """Return coprime positive rows in the strict cycle-facing strip."""
    return tuple(
        (u, z, denominator)
        for u in range(min_u, max_u + 1)
        for z in range(1, u)
        if math.gcd(u, z) == 1 and 2 * z > u and 3 * z < 2 * u and (denominator := row_denominator(u, z)) > 1
    )


def iter_legal_binary_masks(u: int, z: int) -> Iterator[tuple[int, ...]]:
    """Yield every nonzero rooted height-one legal bridge as a binary mask."""
    increments = lower_mechanical_increments(u, z)
    mask = [0]

    def visit(phase: int) -> Iterator[tuple[int, ...]]:
        if phase == u:
            if mask[-1] == 0 and any(mask[:-1]):
                yield tuple(mask[:-1])
            return
        current = mask[-1]
        for next_value in (0, 1):
            if current == 0 and next_value == 1 and increments[phase] == 0:
                continue
            mask.append(next_value)
            yield from visit(phase + 1)
            mask.pop()

    yield from visit(0)


def count_legal_binary_masks(u: int, z: int) -> int:
    increments = lower_mechanical_increments(u, z)
    counts = (1, 0)
    for increment in increments:
        next_counts = [0, 0]
        for current, count in enumerate(counts):
            for next_value in (0, 1):
                if current == 0 and next_value == 1 and increment == 0:
                    continue
                next_counts[next_value] += count
        counts = (next_counts[0], next_counts[1])
    return counts[0] - 1


def cyclic_components(values: Sequence[int], *, positive: bool = True) -> tuple[tuple[int, ...], ...]:
    """Return cyclic components of positive or nonzero coordinates."""
    selected = tuple((value > 0) if positive else (value != 0) for value in values)
    u = len(selected)
    if all(selected):
        return (tuple(range(u)),)
    if not any(selected):
        return ()
    zero = selected.index(False)
    components: list[tuple[int, ...]] = []
    current: list[int] = []
    for offset in range(1, u + 1):
        phase = (zero + offset) % u
        if selected[phase]:
            current.append(phase)
        elif current:
            components.append(tuple(current))
            current = []
    if current:
        components.append(tuple(current))
    return tuple(components)


def longest_cyclic_zero_run_from_bits(bits: int, u: int) -> int:
    if bits == 0:
        return u
    positions = [phase for phase in range(u) if bits & (1 << phase)]
    if len(positions) == u:
        return 0
    return max((positions[(index + 1) % len(positions)] - phase - 1) % u for index, phase in enumerate(positions))


def longest_cyclic_zero_run(values: Sequence[int]) -> int:
    bits = sum((value != 0) << phase for phase, value in enumerate(values))
    return longest_cyclic_zero_run_from_bits(bits, len(values))


def parity_quantizer(
    mask: Sequence[int], increments: Sequence[int], denominator: int
) -> tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]:
    """Return exact alpha numerators, parity projection, and parity residual."""
    alpha_numerators = all_transfer_characters(mask, increments, denominator)
    state = tuple(
        2 * nearest_integer(Fraction(alpha_numerators[phase] + denominator * mask[phase], 2 * denominator))
        - mask[phase]
        for phase in range(len(mask))
    )
    residual_values: list[int] = []
    for phase in range(len(mask)):
        numerator = (1 << (increments[phase] + 1)) * state[(phase + 1) % len(mask)] - 3 * state[phase] - mask[phase]
        quotient, remainder = divmod(numerator, 2)
        if remainder:
            raise ArithmeticError("parity quantizer produced a nonintegral residual")
        residual_values.append(quotient)
    residual = tuple(residual_values)
    if any(abs(value) > 3 for value in residual):
        raise ArithmeticError("parity residual escaped the APS bounded alphabet")
    return alpha_numerators, state, residual


def proper_neutral_union_data(
    mask: Sequence[int],
    components: Sequence[Sequence[int]],
    increments: Sequence[int],
    denominator: int,
    *,
    maximum_components: int,
) -> dict[str, object]:
    """Exhaust every nonempty proper positive-state component union."""
    count = len(components)
    if count > maximum_components:
        raise ValueError(f"positive-state component count {count} exceeds exact subset limit {maximum_components}")
    if count <= 1:
        return {
            "tested": 0,
            "neutral": 0,
            "minimum_support": "",
            "maximum_zero_run": "",
            "minimum_mask": "",
        }
    component_characters: list[int] = []
    component_bits: list[int] = []
    for component in components:
        source = tuple(int(mask[phase] and phase in component) for phase in range(len(mask)))
        component_characters.append(transfer_character(source, increments) % denominator)
        component_bits.append(sum(value << phase for phase, value in enumerate(source)))
    subset_count = 1 << count
    residues = [0] * subset_count
    support_bits = [0] * subset_count
    tested = neutral = 0
    minimum_support: int | None = None
    maximum_zero_run: int | None = None
    minimum_mask_bits = 0
    for subset in range(1, subset_count - 1):
        least_bit = subset & -subset
        index = least_bit.bit_length() - 1
        previous = subset ^ least_bit
        residues[subset] = (residues[previous] + component_characters[index]) % denominator
        support_bits[subset] = support_bits[previous] | component_bits[index]
        bits = support_bits[subset]
        if bits == 0:
            continue
        tested += 1
        if residues[subset] != 0:
            continue
        neutral += 1
        support = bits.bit_count()
        zero_run = longest_cyclic_zero_run_from_bits(bits, len(mask))
        if minimum_support is None or (support, bits) < (minimum_support, minimum_mask_bits):
            minimum_support = support
            minimum_mask_bits = bits
        if maximum_zero_run is None or zero_run > maximum_zero_run:
            maximum_zero_run = zero_run
    return {
        "tested": tested,
        "neutral": neutral,
        "minimum_support": "" if minimum_support is None else minimum_support,
        "maximum_zero_run": "" if maximum_zero_run is None else maximum_zero_run,
        "minimum_mask": ""
        if minimum_support is None
        else json.dumps([phase for phase in range(len(mask)) if minimum_mask_bits & (1 << phase)]),
    }


def mask_record(
    mask: tuple[int, ...],
    *,
    u: int,
    z: int,
    denominator: int,
    mask_index: int,
    maximum_union_components: int,
) -> dict[str, object]:
    increments = lower_mechanical_increments(u, z)
    alpha_numerators, state, residual = parity_quantizer(mask, increments, denominator)
    components = cyclic_components(state)
    union_data = proper_neutral_union_data(
        mask,
        components,
        increments,
        denominator,
        maximum_components=maximum_union_components,
    )
    top_support = tuple(phase for phase, value in enumerate(mask) if value)
    source = tuple(mask[phase] + 2 * residual[phase] for phase in range(u))
    entrance_walls = []
    exit_walls = []
    for phase in range(u):
        next_phase = (phase + 1) % u
        if state[phase] == 0 < state[next_phase]:
            entrance_walls.append((phase, increments[phase], state[next_phase], residual[phase]))
        if state[phase] > 0 == state[next_phase]:
            exit_walls.append((phase, state[phase], mask[phase], residual[phase]))
    full_neutral = int(alpha_numerators[0] % denominator == 0)
    return {
        "n": u + z,
        "u": u,
        "z": z,
        "denominator": denominator,
        "mask_index": mask_index,
        "top_mask": json.dumps(mask),
        "top_support": json.dumps(top_support),
        "top_support_size": len(top_support),
        "top_component_count": len(cyclic_components(mask)),
        "parity_state": json.dumps(state),
        "positive_state_component_count": len(components),
        "state_positive_everywhere": int(all(value > 0 for value in state)),
        "longest_state_zero_run": longest_cyclic_zero_run(state),
        "parity_residual": json.dumps(residual),
        "parity_residual_support_size": sum(value != 0 for value in residual),
        "parity_source_support_size": sum(value != 0 for value in source),
        "longest_parity_source_zero_run": longest_cyclic_zero_run(source),
        "entrance_walls": json.dumps(entrance_walls),
        "exit_walls": json.dumps(exit_walls),
        "full_binary_neutral": full_neutral,
        "proper_component_unions_tested": union_data["tested"],
        "proper_neutral_component_unions": union_data["neutral"],
        "minimum_proper_neutral_support": union_data["minimum_support"],
        "maximum_proper_neutral_zero_run": union_data["maximum_zero_run"],
        "minimum_proper_neutral_mask": union_data["minimum_mask"],
        "top_atomic": int(int(union_data["neutral"]) == 0),
    }


def _write_checkpoint(
    path: Path,
    *,
    status: str,
    row: tuple[int, int] | None,
    counters: dict[str, int],
    extremizers: dict[str, dict[str, object]],
) -> None:
    path.write_text(
        json.dumps({"status": status, "row": row, "counters": counters, "extremizers": extremizers}, indent=2) + "\n",
        encoding="utf-8",
    )


def _write_summary(
    path: Path,
    *,
    args: argparse.Namespace,
    status: str,
    counters: dict[str, int],
    extremizers: dict[str, dict[str, object]],
) -> None:
    lines = [
        "# APS Cycle-Facing Top-Mask Parity Atlas",
        "",
        f"Status: {status}",
        "",
        f"- exact row range: `$u\\in[{args.min_u},{args.max_u}]$`",
        "- row filter: `gcd(u,z)=1`, `D>1`, and `1/2<z/u<2/3`",
        f"- maximum exact component count: `{args.maximum_union_components}`",
        f"- rows completed: `{counters['rows']}`",
        f"- masks processed: `{counters['masks']}`",
        f"- proper component unions tested: `{counters['unions_tested']}`",
        f"- full binary neutral masks: `{counters['full_neutral']}`",
        f"- masks with a proper neutral union: `{counters['proper_neutral_masks']}`",
        f"- top-atomic masks: `{counters['top_atomic']}`",
        f"- positive-everywhere parity states: `{counters['positive_everywhere']}`",
        f"- masks CSV: `{args.output_prefix}_masks.csv`",
        f"- rows CSV: `{args.output_prefix}_rows.csv`",
        f"- events JSONL: `{args.output_prefix}_events.jsonl`",
        f"- checkpoint: `{args.output_prefix}_checkpoint.json`",
        f"- session: `{args.session_name or 'not supplied'}`",
        f"- log: `{args.log_path or 'not supplied'}`",
        "",
        "## Adversarial Extremizers",
        "",
        "```json",
        json.dumps(extremizers, indent=2),
        "```",
        "",
        "This is an exact finite atlas on the stated rows. No claim is made outside that domain.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _update_extremizers(extremizers: dict[str, dict[str, object]], record: dict[str, object]) -> tuple[str, ...]:
    events: list[str] = []
    metrics = {
        "maximum_components": (int(record["positive_state_component_count"]), 1),
        "maximum_source_zero_run": (int(record["longest_parity_source_zero_run"]), 1),
        "minimum_nonzero_residual_rank": (int(record["parity_residual_support_size"]), -1),
    }
    for name, (value, direction) in metrics.items():
        if name == "minimum_nonzero_residual_rank" and value == 0:
            continue
        old = extremizers.get(name)
        old_value = None if old is None else int(old["metric"])
        improves = old_value is None or (value > old_value if direction > 0 else value < old_value)
        if improves:
            extremizers[name] = {"metric": value, "record": record}
            events.append(name)
    for name, field in (
        ("first_full_binary_neutral", "full_binary_neutral"),
        ("first_proper_neutral_union", "proper_neutral_component_unions"),
        ("first_connected_top_atomic", "state_positive_everywhere"),
    ):
        if name in extremizers or not int(record[field]):
            continue
        if name == "first_connected_top_atomic" and not int(record["top_atomic"]):
            continue
        extremizers[name] = {"metric": 1, "record": record}
        events.append(name)
    return tuple(events)


def _new_row_counts() -> dict[str, int | None]:
    return {
        "processed": 0,
        "full_neutral": 0,
        "proper_neutral_masks": 0,
        "top_atomic": 0,
        "positive_everywhere": 0,
        "max_components": 0,
        "max_source_zero_run": 0,
        "min_residual_rank": None,
        "min_full_support": None,
        "min_proper_support": None,
    }


def _update_counts(row_counts: dict[str, int | None], counters: dict[str, int], record: dict[str, object]) -> None:
    row_counts["processed"] = int(row_counts["processed"] or 0) + 1
    for key, field in (
        ("full_neutral", "full_binary_neutral"),
        ("top_atomic", "top_atomic"),
        ("positive_everywhere", "state_positive_everywhere"),
    ):
        row_counts[key] = int(row_counts[key] or 0) + int(record[field])
        counters[key] += int(record[field])
    has_proper_neutral = int(int(record["proper_neutral_component_unions"]) > 0)
    row_counts["proper_neutral_masks"] = int(row_counts["proper_neutral_masks"] or 0) + has_proper_neutral
    counters["proper_neutral_masks"] += has_proper_neutral
    row_counts["max_components"] = max(
        int(row_counts["max_components"] or 0), int(record["positive_state_component_count"])
    )
    row_counts["max_source_zero_run"] = max(
        int(row_counts["max_source_zero_run"] or 0), int(record["longest_parity_source_zero_run"])
    )
    residual_rank = int(record["parity_residual_support_size"])
    if residual_rank:
        old_rank = row_counts["min_residual_rank"]
        row_counts["min_residual_rank"] = residual_rank if old_rank is None else min(old_rank, residual_rank)
    if int(record["full_binary_neutral"]):
        support = int(record["top_support_size"])
        old_support = row_counts["min_full_support"]
        row_counts["min_full_support"] = support if old_support is None else min(old_support, support)
    if record["minimum_proper_neutral_support"] != "":
        support = int(record["minimum_proper_neutral_support"])
        old_support = row_counts["min_proper_support"]
        row_counts["min_proper_support"] = support if old_support is None else min(old_support, support)
    counters["masks"] += 1
    counters["unions_tested"] += int(record["proper_component_unions_tested"])


def _row_record(*, u: int, z: int, denominator: int, expected: int, counts: dict[str, int | None]) -> dict[str, object]:
    return {
        "n": u + z,
        "u": u,
        "z": z,
        "denominator": denominator,
        "legal_binary_masks": expected,
        "processed_masks": counts["processed"],
        "full_binary_neutral_masks": counts["full_neutral"],
        "masks_with_proper_neutral_union": counts["proper_neutral_masks"],
        "top_atomic_masks": counts["top_atomic"],
        "positive_everywhere_masks": counts["positive_everywhere"],
        "maximum_positive_state_components": counts["max_components"],
        "maximum_parity_source_zero_run": counts["max_source_zero_run"],
        "minimum_nonzero_parity_residual_rank": ""
        if counts["min_residual_rank"] is None
        else counts["min_residual_rank"],
        "minimum_full_neutral_support": "" if counts["min_full_support"] is None else counts["min_full_support"],
        "minimum_proper_neutral_support": "" if counts["min_proper_support"] is None else counts["min_proper_support"],
    }


def run_probe(args: argparse.Namespace, *, out: TextIO | None = sys.stdout) -> dict[str, int]:
    rows = cycle_facing_rows(args.min_u, args.max_u)
    prefix = Path(args.output_prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    masks_path = Path(f"{prefix}_masks.csv")
    rows_path = Path(f"{prefix}_rows.csv")
    events_path = Path(f"{prefix}_events.jsonl")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    summary_path = Path(f"{prefix}_summary.md")
    counters = {
        "rows": 0,
        "masks": 0,
        "unions_tested": 0,
        "full_neutral": 0,
        "proper_neutral_masks": 0,
        "top_atomic": 0,
        "positive_everywhere": 0,
    }
    extremizers: dict[str, dict[str, object]] = {}
    with (
        masks_path.open("w", newline="", encoding="utf-8") as mask_handle,
        rows_path.open("w", newline="", encoding="utf-8") as row_handle,
        events_path.open("w", encoding="utf-8") as event_handle,
    ):
        mask_writer = csv.DictWriter(mask_handle, fieldnames=MASK_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        mask_writer.writeheader()
        row_writer.writeheader()
        mask_handle.flush()
        row_handle.flush()
        event_handle.write(
            json.dumps(
                {
                    "event": "start",
                    "date": date.today().isoformat(),
                    "arguments": vars(args)
                    | {"output_prefix": str(args.output_prefix), "log_path": str(args.log_path)},
                    "rows": rows,
                },
                default=str,
            )
            + "\n"
        )
        event_handle.flush()
        _write_checkpoint(checkpoint_path, status="running", row=None, counters=counters, extremizers=extremizers)
        _write_summary(summary_path, args=args, status="running", counters=counters, extremizers=extremizers)
        for u, z, denominator in rows:
            expected = count_legal_binary_masks(u, z)
            row_counts = _new_row_counts()
            last_heartbeat = time.monotonic()
            for mask_index, mask in enumerate(iter_legal_binary_masks(u, z), start=1):
                record = mask_record(
                    mask,
                    u=u,
                    z=z,
                    denominator=denominator,
                    mask_index=mask_index,
                    maximum_union_components=args.maximum_union_components,
                )
                mask_writer.writerow(record)
                _update_counts(row_counts, counters, record)
                for event in _update_extremizers(extremizers, record):
                    event_handle.write(json.dumps({"event": event, **record}) + "\n")
                    event_handle.flush()
                now = time.monotonic()
                if mask_index % args.checkpoint_interval == 0 or now - last_heartbeat >= args.heartbeat_seconds:
                    mask_handle.flush()
                    _write_checkpoint(
                        checkpoint_path,
                        status="running",
                        row=(u, z),
                        counters=counters,
                        extremizers=extremizers,
                    )
                    if out is not None:
                        print(
                            f"[heartbeat] row=({u},{z}) masks={mask_index}/{expected} "
                            f"total={counters['masks']} full_neutral={counters['full_neutral']} "
                            f"proper_neutral_masks={counters['proper_neutral_masks']}",
                            file=out,
                            flush=True,
                        )
                    last_heartbeat = now
            if int(row_counts["processed"]) != expected:
                raise ArithmeticError("binary mask enumeration count mismatch")
            row_writer.writerow(_row_record(u=u, z=z, denominator=denominator, expected=expected, counts=row_counts))
            row_handle.flush()
            counters["rows"] += 1
            event_handle.write(json.dumps({"event": "row_complete", "u": u, "z": z, **row_counts}) + "\n")
            event_handle.flush()
            _write_checkpoint(
                checkpoint_path,
                status="running",
                row=(u, z),
                counters=counters,
                extremizers=extremizers,
            )
            if out is not None:
                print(
                    f"[row] u={u} z={z} masks={expected} full_neutral={row_counts['full_neutral']} "
                    f"proper_neutral_masks={row_counts['proper_neutral_masks']} "
                    f"positive_everywhere={row_counts['positive_everywhere']}",
                    file=out,
                    flush=True,
                )
        event_handle.write(json.dumps({"event": "complete", "counters": counters}) + "\n")
        event_handle.flush()
    _write_checkpoint(checkpoint_path, status="completed", row=None, counters=counters, extremizers=extremizers)
    _write_summary(summary_path, args=args, status="completed", counters=counters, extremizers=extremizers)
    return counters


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-u", type=int, default=3)
    parser.add_argument("--max-u", type=int, default=20)
    parser.add_argument("--maximum-union-components", type=int, default=20)
    parser.add_argument("--checkpoint-interval", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name")
    parser.add_argument("--log-path", type=Path)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.min_u < 2 or args.max_u < args.min_u:
        raise SystemExit("invalid u range")
    if args.maximum_union_components < 1:
        raise SystemExit("maximum-union-components must be positive")
    if args.checkpoint_interval < 1 or args.heartbeat_seconds <= 0:
        raise SystemExit("checkpoint interval and heartbeat must be positive")
    run_probe(args)


if __name__ == "__main__":
    main()
