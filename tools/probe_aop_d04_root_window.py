#!/usr/bin/env python3
"""Probe the full-first-return optimizer language with exact root windows.

The probe assumes the optimizer alphabet A=(1,1), B=(2,1), a full
coefficient first return, and the verified lower basin.  It enumerates exact
proper-prefix cylinders rooted at the global minimum; it never imposes the
full recurrence equation.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import gmpy2

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.verify_aop_dir04 import (  # noqa: E402
    log2_three_interval,
    optimizer_excursion,
)

FIELDS = (
    "n",
    "u",
    "z",
    "a",
    "b",
    "radius",
    "source_states",
    "survivor_states",
    "minimum_candidate",
    "sample_word",
    "status",
    "elapsed_seconds",
)


@dataclass(frozen=True, slots=True)
class WindowState:
    """One exact root cylinder for a proper optimizer prefix."""

    word: str
    dyadic_residue: int
    dyadic_modulus: int
    endpoint: int
    odd_steps: int
    physical_steps: int
    count_a: int
    count_b: int


@dataclass
class Totals:
    rows_started: int = 0
    rows_completed: int = 0
    rows_excluded: int = 0
    rows_capped: int = 0
    radii_completed: int = 0
    states_examined: int = 0
    maximum_frontier: int = 0


def full_return_upper_floor_interval(n: int, u: int, precision: int = 320) -> tuple[int, int]:
    """Enclose the floor of the AOP-R21.6/R32.5 return ceiling."""
    if n <= 0 or u <= 0:
        raise ValueError("require positive row coordinates")
    interval = log2_three_interval(precision)
    base = gmpy2.get_context().copy()
    base.precision = precision
    lower_context = base.copy()
    lower_context.round = gmpy2.RoundDown
    upper_context = base.copy()
    upper_context.round = gmpy2.RoundUp
    with gmpy2.context(lower_context):
        epsilon_lower = gmpy2.mpfr(n) - gmpy2.mpfr(u) * interval.upper
        delta_lower = gmpy2.exp2(epsilon_lower) - 1
    with gmpy2.context(upper_context):
        epsilon_upper = gmpy2.mpfr(n) - gmpy2.mpfr(u) * interval.lower
        delta_upper = gmpy2.exp2(epsilon_upper) - 1
    if delta_lower <= 0:
        raise ValueError("row is not certified positive at requested precision")
    numerator = 319 * u + 344
    with gmpy2.context(lower_context):
        quotient_lower = gmpy2.mpfr(numerator) / (1215 * delta_upper)
    with gmpy2.context(upper_context):
        quotient_upper = gmpy2.mpfr(numerator) / (1215 * delta_lower)
    return int(gmpy2.floor(quotient_lower)), int(gmpy2.floor(quotient_upper))


def certified_full_return_upper(n: int, u: int, precision: int = 320) -> int:
    """Return a certified integral upper bound from AOP-R21.6/R32.5."""
    return full_return_upper_floor_interval(n, u, precision)[1]


def combined_root_class(state: WindowState) -> tuple[int, int]:
    """Impose the forced incoming A excursion, hence x == 1 (mod 3)."""
    residue = state.dyadic_residue
    modulus = state.dyadic_modulus
    multiplier = ((1 - residue) * pow(modulus, -1, 3)) % 3
    return residue + multiplier * modulus, 3 * modulus


def first_candidate_at_least(residue: int, modulus: int, lower: int) -> int:
    """Return the first positive member of a class at least ``lower``."""
    if residue <= 0:
        residue += modulus
    if residue >= lower:
        return residue
    return residue + ((lower - residue + modulus - 1) // modulus) * modulus


def extend_state(state: WindowState, letter: str) -> WindowState:
    """Append one excursion while retaining the least dyadic root lift."""
    run_length = 1 if letter == "A" else 2
    target = 1 if letter == "A" else 11
    target_modulus = 2 ** (run_length + 2)
    lift_count = 2 ** (run_length + 1)
    odd_multiplier = 3**state.odd_steps
    chosen_lift = None
    lifted_endpoint = None
    for lift in range(lift_count):
        candidate_endpoint = state.endpoint + 2 * odd_multiplier * lift
        if candidate_endpoint % target_modulus == target:
            chosen_lift = lift
            lifted_endpoint = candidate_endpoint
            break
    if chosen_lift is None or lifted_endpoint is None:
        raise ArithmeticError("optimizer cylinder did not have a unique lift")
    return WindowState(
        word=state.word + letter,
        dyadic_residue=state.dyadic_residue + chosen_lift * state.dyadic_modulus,
        dyadic_modulus=state.dyadic_modulus * lift_count,
        endpoint=optimizer_excursion(lifted_endpoint, run_length),
        odd_steps=state.odd_steps + run_length,
        physical_steps=state.physical_steps + run_length + 1,
        count_a=state.count_a + (letter == "A"),
        count_b=state.count_b + (letter == "B"),
    )


def is_proper_first_return_prefix(state: WindowState) -> bool:
    """Test the exact nonpositive coefficient condition at this boundary."""
    return 2**state.physical_steps < 3**state.odd_steps


def initial_state() -> WindowState:
    """Return the forced first B cylinder before the incoming-A CRT lift."""
    return WindowState(
        word="B",
        dyadic_residue=11,
        dyadic_modulus=16,
        endpoint=13,
        odd_steps=2,
        physical_steps=3,
        count_a=0,
        count_b=1,
    )


def append_json(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, sort_keys=True) + "\n")
        handle.flush()


def replace_json(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def write_manifest(
    path: Path,
    status: str,
    rows: tuple[tuple[int, int], ...],
    args: argparse.Namespace,
    totals: Totals,
) -> None:
    text = f"""# AOP D04 Root-Window 01 Operational Manifest

Status: {status}

- Exact domain: declared rows `{rows}`; optimizer profile and full coefficient first return assumed.
- State interval: verified basin `x >= {args.lower}` through the certified AOP-R21.6/R32.5 upper bound.
- Window: exact root cylinders, forced incoming `A`, forced initial `B`, and
  every proper excursion-boundary coefficient discrepancy nonpositive.
- Maximum radius: `{args.max_radius}`; state cap: `{args.state_cap}`.
- Streaming radius records: `{args.output_dir / "radius.csv"}`
- Append-only events: `{args.output_dir / "events.jsonl"}`
- Checkpoint: `{args.output_dir / "checkpoint.json"}`
- Combined stdout/stderr log: `{args.output_dir / "root-window.log"}`
- Detached launch: `screen -dmS aop_d04_root_window_01 /bin/zsh {args.output_dir / "run.zsh"}`
- Status check: `screen -ls | rg aop_d04_root_window_01; tail -n 30 {args.output_dir / "root-window.log"}`
- Scope boundary: this is a sub-recurrence necessary-condition probe; a
  survivor is not a cycle and no row-uniform inference is made.
- Current counters: `{json.dumps(asdict(totals), sort_keys=True)}`
"""
    path.write_text(text, encoding="utf-8")


def parse_row(value: str) -> tuple[int, int]:
    try:
        n_text, u_text = value.split(",", 1)
        return int(n_text), int(u_text)
    except (TypeError, ValueError) as error:
        raise argparse.ArgumentTypeError("row must have form n,u") from error


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--lower", type=int, default=2**71)
    parser.add_argument("--max-radius", type=int, default=64)
    parser.add_argument("--state-cap", type=int, default=5_000_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    args = parser.parse_args(argv)
    if args.lower <= 0 or args.max_radius < 1 or args.state_cap <= 0 or args.heartbeat_seconds <= 0:
        parser.error("limits must be positive")
    return args


def run(args: argparse.Namespace) -> Totals:  # noqa: C901
    args.output_dir.mkdir(parents=True, exist_ok=True)
    radius_path = args.output_dir / "radius.csv"
    events_path = args.output_dir / "events.jsonl"
    checkpoint_path = args.output_dir / "checkpoint.json"
    manifest_path = args.output_dir / "probe-summary.md"
    totals = Totals()
    rows = tuple(args.row)
    write_manifest(manifest_path, "running", rows, args, totals)
    with radius_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        handle.flush()
        for n, u in rows:
            totals.rows_started += 1
            z, a, b = n - u, 2 * (n - u) - u, 2 * u - n
            if not (a >= 0 and b >= 1 and a + 2 * b == u and a + b == z):
                raise ValueError(f"row {(n, u)} has no nonnegative optimizer content")
            upper = certified_full_return_upper(n, u)
            event = {"event": "row_start", "n": n, "u": u, "lower": args.lower, "upper": upper}
            append_json(events_path, event)
            print(f"[row] n={n} u={u} lower={args.lower} upper={upper}", flush=True)
            if upper < args.lower:
                totals.rows_excluded += 1
                totals.rows_completed += 1
                append_json(events_path, {**event, "event": "basin_excluded"})
                continue

            frontier = [initial_state()]
            row_started = time.monotonic()
            last_heartbeat = row_started
            row_status = "hard_band"
            for radius in range(1, min(args.max_radius, z - 1) + 1):
                source_count = len(frontier)
                if radius == 1:
                    residue, modulus = combined_root_class(frontier[0])
                    candidate = first_candidate_at_least(residue, modulus, args.lower)
                    if candidate > upper:
                        frontier = []
                else:
                    next_frontier: list[WindowState] = []
                    for ordinal, state in enumerate(frontier, start=1):
                        totals.states_examined += 1
                        for letter in ("A", "B"):
                            if letter == "A" and state.count_a >= a:
                                continue
                            if letter == "B" and state.count_b >= b:
                                continue
                            extension = extend_state(state, letter)
                            if not is_proper_first_return_prefix(extension):
                                continue
                            residue, modulus = combined_root_class(extension)
                            candidate = first_candidate_at_least(residue, modulus, args.lower)
                            if candidate <= upper:
                                next_frontier.append(extension)
                                if len(next_frontier) > args.state_cap:
                                    row_status = "state_cap"
                                    break
                        now = time.monotonic()
                        if now - last_heartbeat >= args.heartbeat_seconds:
                            payload = {
                                "event": "heartbeat",
                                "n": n,
                                "u": u,
                                "radius": radius,
                                "processed": ordinal,
                                "source_states": source_count,
                                "accepted": len(next_frontier),
                            }
                            append_json(events_path, payload)
                            replace_json(checkpoint_path, {"status": "running", "totals": asdict(totals), **payload})
                            print(
                                f"[heartbeat] n={n} u={u} radius={radius} "
                                f"processed={ordinal}/{source_count} accepted={len(next_frontier)}",
                                flush=True,
                            )
                            last_heartbeat = now
                        if row_status == "state_cap":
                            break
                    frontier = next_frontier

                candidates = []
                for state in frontier:
                    residue, modulus = combined_root_class(state)
                    candidates.append(first_candidate_at_least(residue, modulus, args.lower))
                minimum_candidate = min(candidates) if candidates else ""
                sample_word = frontier[0].word if frontier else ""
                if not frontier:
                    row_status = "excluded"
                elif row_status != "state_cap":
                    row_status = "survives"
                writer.writerow(
                    {
                        "n": n,
                        "u": u,
                        "z": z,
                        "a": a,
                        "b": b,
                        "radius": radius,
                        "source_states": source_count,
                        "survivor_states": len(frontier),
                        "minimum_candidate": minimum_candidate,
                        "sample_word": sample_word,
                        "status": row_status,
                        "elapsed_seconds": f"{time.monotonic() - row_started:.6f}",
                    }
                )
                handle.flush()
                totals.radii_completed += 1
                totals.maximum_frontier = max(totals.maximum_frontier, len(frontier))
                payload = {
                    "event": "radius_complete",
                    "n": n,
                    "u": u,
                    "radius": radius,
                    "survivors": len(frontier),
                    "minimum_candidate": minimum_candidate,
                    "sample_word": sample_word,
                    "status": row_status,
                }
                append_json(events_path, payload)
                replace_json(checkpoint_path, {"status": "running", "totals": asdict(totals), **payload})
                print(
                    f"[radius] n={n} u={u} radius={radius} survivors={len(frontier)} "
                    f"min_candidate={minimum_candidate} status={row_status}",
                    flush=True,
                )
                if row_status in {"excluded", "state_cap"}:
                    break

            totals.rows_completed += 1
            if row_status == "excluded":
                totals.rows_excluded += 1
            elif row_status == "state_cap":
                totals.rows_capped += 1
            append_json(events_path, {"event": "row_complete", "n": n, "u": u, "status": row_status})

    replace_json(checkpoint_path, {"status": "completed", "totals": asdict(totals)})
    write_manifest(manifest_path, "completed", rows, args, totals)
    print(f"[complete] totals={json.dumps(asdict(totals), sort_keys=True)}", flush=True)
    return totals


def main(argv: list[str] | None = None) -> int:
    run(parse_args(argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
