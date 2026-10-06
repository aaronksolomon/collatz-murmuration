#!/usr/bin/env python3
"""Probe forced late-loss completions and mechanical address zero runs.

The probe processes one positive-denominator catalog row at a time, writes and
flushes both result tables after every row, and checkpoints its counters.  It
uses an incremental parity-cylinder lift, avoiding the growing-by-growing
integer multiplication in the older generic cylinder helper.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from dataclasses import dataclass
from itertools import chain
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.maps import accelerated_collatz_step  # noqa: E402

FORCED_FIELDS = (
    "row_type",
    "k",
    "j",
    "n",
    "u",
    "B",
    "prefix_ones",
    "x_B_bits",
    "x_B_mod_2_64",
    "y_B_bits",
    "suffix_range_ok",
    "forced_suffix_ones",
    "required_suffix_ones",
    "forced_suffix_odd_density",
    "odd_density_deficit",
    "odd_count_delta",
    "return_defect_sign",
    "return_defect_bits",
    "return_defect_mod_2_64",
    "return_defect_exact_small",
    "Q_force",
    "selected_root_maximum_walk",
    "first_maximum_walk_violation_position",
    "first_maximum_walk_violation_from_B",
    "first_positive_phase",
    "first_defect_e",
    "first_defect_at_or_after_B",
    "exact_closure",
    "classification",
)

ADDRESS_FIELDS = (
    "row_type",
    "k",
    "j",
    "n",
    "u",
    "alpha",
    "B",
    "tau_B",
    "zero_run",
    "zero_run_over_n",
    "R_B_bits",
    "R_B_mod_2_64",
    "c_B",
)


@dataclass(frozen=True)
class CylinderState:
    """Least residue and endpoint after a realized parity prefix."""

    residue: int
    endpoint: int
    odd_coefficient: int
    modulus: int


def mechanical_rooted_word(length: int, odd_steps: int) -> tuple[int, ...]:
    """Return the lower-mechanical parity word at its displayed zero bridge."""
    if length <= 0 or not 0 < odd_steps <= length:
        raise ValueError("mechanical word requires length >= odd_steps > 0")
    zero_steps = length - odd_steps
    bits: list[int] = []
    for phase in range(odd_steps):
        gap = ((phase + 1) * zero_steps) // odd_steps - (phase * zero_steps) // odd_steps
        bits.append(1)
        bits.extend((0,) * gap)
    if len(bits) != length or sum(bits) != odd_steps:
        raise ArithmeticError("mechanical construction has inconsistent dimensions")
    return tuple(bits)


def extend_cylinder_state(state: CylinderState, bit: int) -> tuple[CylinderState, int]:
    """Append one parity bit and return the new state and lifted address bit."""
    if bit not in {0, 1}:
        raise ValueError("parity bit must be zero or one")
    residue = state.residue
    endpoint = state.endpoint
    lift_bit = (bit - (endpoint & 1)) & 1
    if lift_bit:
        residue += state.modulus
        endpoint += state.odd_coefficient
    if endpoint & 1 != bit:
        raise ArithmeticError("incremental lift failed to realize the requested bit")
    endpoint = accelerated_collatz_step(endpoint)
    coefficient = state.odd_coefficient * (3 if bit else 1)
    return (
        CylinderState(
            residue=residue,
            endpoint=endpoint,
            odd_coefficient=coefficient,
            modulus=state.modulus << 1,
        ),
        lift_bit,
    )


def cylinder_state(word: tuple[int, ...]) -> CylinderState:
    """Return the incremental cylinder state of ``word``."""
    state = CylinderState(residue=0, endpoint=0, odd_coefficient=1, modulus=1)
    for bit in word:
        state, _ = extend_cylinder_state(state, bit)
    return state


def _log2_int(value: int) -> float:
    """Return a stable base-two logarithm without converting a huge int."""
    if value <= 0:
        raise ValueError("logarithm requires a positive integer")
    shift = max(0, value.bit_length() - 53)
    return math.log2(value >> shift) + shift


def _signed_mod(value: int, modulus: int) -> int:
    return abs(value) % modulus


def address_records(
    *,
    word: tuple[int, ...],
    row: dict[str, str],
    alphas: tuple[float, ...],
) -> list[dict[str, object]]:
    """Return continuation-zero records for all requested proportional caps."""
    n = len(word)
    caps = {min(n, math.ceil(alpha * n)): alpha for alpha in alphas}
    state = CylinderState(residue=0, endpoint=0, odd_coefficient=1, modulus=1)
    starts: dict[int, tuple[int, int, float]] = {}
    taus: dict[int, int] = {}
    for index, bit in enumerate(word):
        if index in caps:
            residue_bits = state.residue.bit_length()
            growth = _log2_int(max(1, state.residue)) / index if index else 0.0
            starts[index] = (state.residue, residue_bits, growth)
        state, lift_bit = extend_cylinder_state(state, bit)
        if lift_bit:
            for cap in starts:
                if cap <= index and cap not in taus:
                    taus[cap] = index
        if len(taus) == len(caps):
            break

    records: list[dict[str, object]] = []
    for cap, alpha in sorted(caps.items()):
        residue, residue_bits, growth = starts[cap]
        tau = taus.get(cap, n)
        records.append(
            {
                "row_type": row["row_type"],
                "k": row["k"],
                "j": row["j"],
                "n": n,
                "u": row["u"],
                "alpha": f"{alpha:.2f}",
                "B": cap,
                "tau_B": tau,
                "zero_run": tau - cap,
                "zero_run_over_n": f"{(tau - cap) / n:.12g}",
                "R_B_bits": residue_bits,
                "R_B_mod_2_64": residue % (1 << 64),
                "c_B": f"{growth:.12g}",
            }
        )
    return records


def forced_record(  # noqa: C901
    *, word: tuple[int, ...], row: dict[str, str]
) -> dict[str, object]:
    """Return the deterministic quarter-prefix completion record for one row."""
    n = len(word)
    u = int(row["u"])
    cap = math.ceil(n / 4)
    prefix = word[:cap]
    prefix_state = cylinder_state(prefix)
    x_b = prefix_state.residue
    y_b = prefix_state.endpoint
    suffix_length = n - cap
    suffix_range_ok = y_b < (1 << suffix_length)
    base = {
        "row_type": row["row_type"],
        "k": row["k"],
        "j": row["j"],
        "n": n,
        "u": u,
        "B": cap,
        "prefix_ones": sum(prefix),
        "x_B_bits": x_b.bit_length(),
        "x_B_mod_2_64": x_b % (1 << 64),
        "y_B_bits": y_b.bit_length(),
        "suffix_range_ok": suffix_range_ok,
    }
    if not suffix_range_ok:
        return {
            **base,
            "forced_suffix_ones": "",
            "required_suffix_ones": "",
            "forced_suffix_odd_density": "",
            "odd_density_deficit": "",
            "odd_count_delta": "",
            "return_defect_sign": "",
            "return_defect_bits": "",
            "return_defect_mod_2_64": "",
            "return_defect_exact_small": "",
            "Q_force": "",
            "selected_root_maximum_walk": "",
            "first_maximum_walk_violation_position": "",
            "first_maximum_walk_violation_from_B": "",
            "first_positive_phase": "",
            "first_defect_e": "",
            "first_defect_at_or_after_B": "",
            "exact_closure": False,
            "classification": "suffix_range_failure",
        }

    suffix = bytearray()
    endpoint = y_b
    suffix_ones = 0
    for _ in range(suffix_length):
        bit = endpoint & 1
        suffix.append(bit)
        suffix_ones += bit
        endpoint = accelerated_collatz_step(endpoint)

    total_ones = sum(prefix) + suffix_ones
    required_suffix_ones = u - sum(prefix)
    suffix_density = suffix_ones / suffix_length
    density_deficit = (required_suffix_ones - suffix_ones) / suffix_length
    odd_delta = total_ones - u
    defect = endpoint - x_b
    exact_closure = defect == 0
    if defect:
        quality = _log2_int(min(x_b, endpoint)) - _log2_int(abs(defect))
    else:
        quality = math.inf

    zero_steps = n - total_ones
    odd_index = 0
    min_bridge = 0
    first_positive: int | None = None
    first_e: int | None = None
    first_maximum_walk_violation: int | None = None
    for position, bit in enumerate(chain(prefix, suffix)):
        if not bit:
            continue
        zeros_before = position - odd_index
        height = (odd_index * zero_steps) // total_ones - zeros_before
        if height < 0 and first_maximum_walk_violation is None:
            first_maximum_walk_violation = position
        min_bridge = min(min_bridge, height)
        if height > 0 and first_positive is None:
            first_positive = odd_index
            if total_ones == u:
                first_e = (odd_index * n) // u - 1
        odd_index += 1
    maximum_walk = min_bridge >= 0

    if exact_closure:
        classification = "exact_closure"
    elif odd_delta:
        classification = "odd_count_mismatch"
    elif not maximum_walk:
        classification = "selected_root_not_maximum_walk"
    elif first_e is None or first_e < cap:
        classification = "first_defect_before_cap_or_absent"
    else:
        classification = "late_branch_survivor"

    defect_bits = abs(defect).bit_length()
    return {
        **base,
        "forced_suffix_ones": suffix_ones,
        "required_suffix_ones": required_suffix_ones,
        "forced_suffix_odd_density": f"{suffix_density:.12g}",
        "odd_density_deficit": f"{density_deficit:.12g}",
        "odd_count_delta": odd_delta,
        "return_defect_sign": (defect > 0) - (defect < 0),
        "return_defect_bits": defect_bits,
        "return_defect_mod_2_64": _signed_mod(defect, 1 << 64),
        "return_defect_exact_small": defect if defect_bits <= 4096 else "",
        "Q_force": "inf" if math.isinf(quality) else f"{quality:.12g}",
        "selected_root_maximum_walk": maximum_walk,
        "first_maximum_walk_violation_position": (
            "" if first_maximum_walk_violation is None else first_maximum_walk_violation
        ),
        "first_maximum_walk_violation_from_B": (
            "" if first_maximum_walk_violation is None else first_maximum_walk_violation - cap
        ),
        "first_positive_phase": "" if first_positive is None else first_positive,
        "first_defect_e": "" if first_e is None else first_e,
        "first_defect_at_or_after_B": first_e is not None and first_e >= cap,
        "exact_closure": exact_closure,
        "classification": classification,
    }


def _write_progress(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n")
    temporary.replace(path)


def _read_rows(path: Path, *, min_n: int, max_n: int) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    return [row for row in rows if row["D_positive"] == "True" and min_n <= int(row["n"]) <= max_n]


def run(args: argparse.Namespace) -> None:
    rows = _read_rows(args.catalog, min_n=args.min_n, max_n=args.max_n)
    args.forced_output.parent.mkdir(parents=True, exist_ok=True)
    args.address_output.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    forced_counts: dict[str, int] = {}
    max_zero_run = 0
    max_zero_row = ""
    with (
        args.forced_output.open("w", newline="") as forced_handle,
        args.address_output.open("w", newline="") as address_handle,
    ):
        forced_writer = csv.DictWriter(forced_handle, fieldnames=FORCED_FIELDS)
        address_writer = csv.DictWriter(address_handle, fieldnames=ADDRESS_FIELDS)
        forced_writer.writeheader()
        address_writer.writeheader()
        forced_handle.flush()
        address_handle.flush()
        for ordinal, row in enumerate(rows, start=1):
            n = int(row["n"])
            u = int(row["u"])
            row_started = time.monotonic()
            word = mechanical_rooted_word(n, u)
            forced = forced_record(word=word, row=row)
            addresses = address_records(word=word, row=row, alphas=args.alphas)
            forced_writer.writerow(forced)
            address_writer.writerows(addresses)
            forced_handle.flush()
            address_handle.flush()
            classification = str(forced["classification"])
            forced_counts[classification] = forced_counts.get(classification, 0) + 1
            for address in addresses:
                run_length = int(address["zero_run"])
                if run_length > max_zero_run:
                    max_zero_run = run_length
                    max_zero_row = f"({n},{u}),alpha={address['alpha']}"
            elapsed = time.monotonic() - started
            progress = {
                "status": "running",
                "rows_completed": ordinal,
                "rows_total": len(rows),
                "current_n": n,
                "elapsed_seconds": elapsed,
                "forced_classifications": forced_counts,
                "max_zero_run": max_zero_run,
                "max_zero_row": max_zero_row,
                "arguments": vars_for_json(args),
            }
            _write_progress(args.progress, progress)
            print(
                f"[row] {ordinal}/{len(rows)} n={n} class={classification} "
                f"max_zero_run={max_zero_run} row_seconds={time.monotonic() - row_started:.3f}",
                flush=True,
            )
    final = {
        "status": "complete",
        "rows_completed": len(rows),
        "rows_total": len(rows),
        "elapsed_seconds": time.monotonic() - started,
        "forced_classifications": forced_counts,
        "max_zero_run": max_zero_run,
        "max_zero_row": max_zero_row,
        "arguments": vars_for_json(args),
    }
    _write_progress(args.progress, final)
    args.summary.write_text(
        "# Wall Forced-Completion and Address Pilot\n\n"
        f"- status: complete\n- catalog rows: {len(rows)}\n"
        f"- domain: positive-$D$ catalog rows with ${args.min_n}\\le n\\le{args.max_n}$\n"
        f"- forced classifications: `{json.dumps(forced_counts, sort_keys=True)}`\n"
        f"- maximum observed address zero run: `{max_zero_run}` at `{max_zero_row}`\n"
        f"- forced rows: `{args.forced_output}`\n- address rows: `{args.address_output}`\n"
        f"- progress metadata: `{args.progress}`\n\n"
        "The integer columns store exact counts and bounded residue checksums. Huge return "
        "defects are represented by sign, bit length, and residue modulo $2^{64}$; exact "
        "decimal expansion is retained only through 4096 bits. No claim is made beyond "
        "the displayed finite catalog domain.\n"
    )
    print(f"[complete] rows={len(rows)} summary={args.summary}", flush=True)


def vars_for_json(args: argparse.Namespace) -> dict[str, object]:
    return {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=Path("data/convergents_log2_3.csv"))
    parser.add_argument("--min-n", type=int, default=505)
    parser.add_argument("--max-n", type=int, default=1_000_000)
    parser.add_argument("--alphas", type=float, nargs="+", default=(0.10, 0.15, 0.20, 0.25, 0.30))
    parser.add_argument("--forced-output", type=Path, required=True)
    parser.add_argument("--address-output", type=Path, required=True)
    parser.add_argument("--progress", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    args = parser.parse_args()
    args.alphas = tuple(args.alphas)
    return args


if __name__ == "__main__":
    run(parse_args())
