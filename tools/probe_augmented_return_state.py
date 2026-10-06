"""Augment triangular low-entry states with conservative return-quality bounds.

This is a bridge between exact low-entry enumeration and a theorem-facing
automaton.  The existing triangular state counter compresses the parity
language but throws away exact height.  This probe keeps interval summaries for
the start and current terminal values, then reports how many compressed states
could still possibly meet return-quality thresholds.

The bounds are conservative: if a state interval could contain a near return,
it is retained by the threshold even if no exact path in the state does.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
import time
from dataclasses import dataclass
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class IntervalState:
    """Compressed triangular state with conservative height intervals."""

    value_mod: int
    multiplier_mod: int
    ones: int
    start_lo_bucket: int
    start_hi_bucket: int
    terminal_lo_bucket: int
    terminal_hi_bucket: int


@dataclass(frozen=True)
class IntervalPayload:
    """Weight and interval hull represented by one compressed state."""

    weight: int
    start_lo: int
    start_hi: int
    terminal_lo: int
    terminal_hi: int


@dataclass(frozen=True)
class LayerStats:
    """One layer of augmented state growth."""

    step: int
    states: int
    weight: int
    transitions: int
    merges: int
    row_prunes: int
    q_upper: tuple[tuple[float, int, int], ...]


@dataclass(frozen=True)
class AugmentedResult:
    """One augmented return-state result."""

    row: tuple[int, int]
    cap_bits: int
    bucket_bits: int
    count: int
    states_peak: int
    transitions: int
    merges: int
    row_prunes: int
    final_q_upper: tuple[tuple[float, int, int], ...]
    layers: tuple[LayerStats, ...]


def bucket(value: int, *, bucket_bits: int) -> int:
    """Return a fixed-width numeric bucket index."""
    return value >> bucket_bits


def state_key(
    *,
    value_mod: int,
    multiplier_mod: int,
    ones: int,
    start_lo: int,
    start_hi: int,
    terminal_lo: int,
    terminal_hi: int,
    bucket_bits: int,
) -> IntervalState:
    """Build a state key from exact intervals."""
    return IntervalState(
        value_mod=value_mod,
        multiplier_mod=multiplier_mod,
        ones=ones,
        start_lo_bucket=bucket(start_lo, bucket_bits=bucket_bits),
        start_hi_bucket=bucket(start_hi, bucket_bits=bucket_bits),
        terminal_lo_bucket=bucket(terminal_lo, bucket_bits=bucket_bits),
        terminal_hi_bucket=bucket(terminal_hi, bucket_bits=bucket_bits),
    )


def add_state(
    states: dict[IntervalState, IntervalPayload],
    key: IntervalState,
    payload: IntervalPayload,
) -> int:
    """Add a state payload and return whether it merged."""
    current = states.get(key)
    if current is None:
        states[key] = payload
        return 0
    states[key] = IntervalPayload(
        weight=current.weight + payload.weight,
        start_lo=min(current.start_lo, payload.start_lo),
        start_hi=max(current.start_hi, payload.start_hi),
        terminal_lo=min(current.terminal_lo, payload.terminal_lo),
        terminal_hi=max(current.terminal_hi, payload.terminal_hi),
    )
    return 1


def return_quality_upper(payload: IntervalPayload) -> float:
    """Return conservative upper bound for return quality over intervals."""
    start_lo, start_hi = payload.start_lo, payload.start_hi
    terminal_lo, terminal_hi = payload.terminal_lo, payload.terminal_hi
    if start_hi <= 0 or terminal_hi <= 0:
        return float("-inf")
    if not (start_hi < terminal_lo or terminal_hi < start_lo):
        return float("inf")
    if start_hi < terminal_lo:
        gap = terminal_lo - start_hi
        numerator = start_hi
    else:
        gap = start_lo - terminal_hi
        numerator = terminal_hi
    if gap <= 0:
        return float("inf")
    if numerator <= 0:
        return float("-inf")
    return log2(numerator) - log2(gap)


def q_upper_summary(
    states: dict[IntervalState, IntervalPayload],
    thresholds: tuple[float, ...],
) -> tuple[tuple[float, int, int], ...]:
    """Return ``(threshold, states, weight)`` whose Q upper bound passes."""
    summaries = []
    values = tuple((return_quality_upper(payload), payload.weight) for payload in states.values())
    for threshold in thresholds:
        passing = tuple((q, weight) for q, weight in values if q >= threshold)
        summaries.append((threshold, len(passing), sum(weight for _q, weight in passing)))
    return tuple(summaries)


def count_augmented_states(
    *,
    row: tuple[int, int],
    cap_bits: int,
    bucket_bits: int,
    thresholds: tuple[float, ...],
    max_states: int | None,
    progress_every_layer: int,
) -> AugmentedResult:
    """Run augmented triangular DP for one row/cap."""
    length, odd_steps = row
    initial_key = state_key(
        value_mod=0,
        multiplier_mod=1,
        ones=0,
        start_lo=0,
        start_hi=0,
        terminal_lo=0,
        terminal_hi=0,
        bucket_bits=bucket_bits,
    )
    states: dict[IntervalState, IntervalPayload] = {
        initial_key: IntervalPayload(
            weight=1,
            start_lo=0,
            start_hi=0,
            terminal_lo=0,
            terminal_hi=0,
        )
    }
    started = time.monotonic()
    powers_three = [1]
    for _ in range(length):
        powers_three.append(powers_three[-1] * 3)
    layers = [
        LayerStats(
            step=0,
            states=1,
            weight=1,
            transitions=0,
            merges=0,
            row_prunes=0,
            q_upper=q_upper_summary(states, thresholds),
        )
    ]

    for step in range(length):
        remaining_after = length - step - 1
        current_modulus = 1 << (length - step)
        next_modulus = 1 << remaining_after if remaining_after else 1
        lift_bits = (0, 1) if step < cap_bits else (0,)
        next_states: dict[IntervalState, IntervalPayload] = {}
        transitions = 0
        merges = 0
        row_prunes = 0
        for key, payload in states.items():
            exact_multiplier = powers_three[key.ones]
            for lift_bit in lift_bits:
                transitions += 1
                lifted_mod = (key.value_mod + key.multiplier_mod * lift_bit) % current_modulus
                parity = lifted_mod & 1
                next_ones = key.ones + parity
                if next_ones > odd_steps or next_ones + remaining_after < odd_steps:
                    row_prunes += 1
                    continue

                start_add = (lift_bit << step) if step < cap_bits else 0
                start_lo = payload.start_lo + start_add
                start_hi = payload.start_hi + start_add
                terminal_add = exact_multiplier * lift_bit
                if parity:
                    terminal_lo = (3 * (payload.terminal_lo + terminal_add) + 1) // 2
                    terminal_hi = (3 * (payload.terminal_hi + terminal_add) + 1) // 2
                    next_value = ((3 * lifted_mod + 1) // 2) % next_modulus
                    next_multiplier = (3 * key.multiplier_mod) % next_modulus
                else:
                    terminal_lo = (payload.terminal_lo + terminal_add) // 2
                    terminal_hi = (payload.terminal_hi + terminal_add) // 2
                    next_value = (lifted_mod // 2) % next_modulus
                    next_multiplier = key.multiplier_mod % next_modulus
                next_key = state_key(
                    value_mod=next_value,
                    multiplier_mod=next_multiplier,
                    ones=next_ones,
                    start_lo=start_lo,
                    start_hi=start_hi,
                    terminal_lo=terminal_lo,
                    terminal_hi=terminal_hi,
                    bucket_bits=bucket_bits,
                )
                merges += add_state(
                    next_states,
                    next_key,
                    IntervalPayload(
                        weight=payload.weight,
                        start_lo=start_lo,
                        start_hi=start_hi,
                        terminal_lo=terminal_lo,
                        terminal_hi=terminal_hi,
                    ),
                )
        states = next_states
        if max_states is not None and len(states) > max_states:
            raise RuntimeError(
                f"state cap exceeded at step {step + 1}: {len(states)} > {max_states}"
            )
        if progress_every_layer and (step + 1 == length or (step + 1) % progress_every_layer == 0):
            elapsed = max(time.monotonic() - started, 1e-9)
            print(
                f"[progress row=({length},{odd_steps}) B={cap_bits} bucket={bucket_bits}] "
                f"step={step + 1}/{length} states={len(states)} "
                f"weight={sum(payload.weight for payload in states.values())} "
                f"elapsed={elapsed / 60:.1f}m",
                file=sys.stderr,
                flush=True,
            )
        layers.append(
            LayerStats(
                step=step + 1,
                states=len(states),
                weight=sum(payload.weight for payload in states.values()),
                transitions=transitions,
                merges=merges,
                row_prunes=row_prunes,
                q_upper=q_upper_summary(states, thresholds),
            )
        )
    count = sum(payload.weight for key, payload in states.items() if key.ones == odd_steps)
    return AugmentedResult(
        row=row,
        cap_bits=cap_bits,
        bucket_bits=bucket_bits,
        count=count,
        states_peak=max(layer.states for layer in layers),
        transitions=sum(layer.transitions for layer in layers),
        merges=sum(layer.merges for layer in layers),
        row_prunes=sum(layer.row_prunes for layer in layers),
        final_q_upper=q_upper_summary(states, thresholds),
        layers=tuple(layers),
    )


def selected_layers(layers: tuple[LayerStats, ...], *, every: int) -> tuple[LayerStats, ...]:
    """Return compact layer sample."""
    if every <= 0:
        return layers
    last = layers[-1].step
    return tuple(layer for layer in layers if layer.step in {0, last} or layer.step % every == 0)


def format_q_summary(summary: tuple[tuple[float, int, int], ...]) -> str:
    """Format Q-upper threshold counts compactly."""
    return "; ".join(
        f"Q>={threshold:g}: {states}/{weight}" for threshold, states, weight in summary
    )


def print_report(results: tuple[AugmentedResult, ...], *, layer_every: int) -> None:
    """Print markdown report."""
    print("# Augmented Return-State Growth")
    print()
    if not results:
        print("No results.")
        return
    print(
        "| row | B | bucket bits | accepted weight | peak states | transitions | "
        "merges | row prunes | final Q-upper states/weight |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for result in results:
        print(
            f"| ({result.row[0]},{result.row[1]}) | {result.cap_bits} | "
            f"{result.bucket_bits} | {result.count} | {result.states_peak} | "
            f"{result.transitions} | {result.merges} | {result.row_prunes} | "
            f"{format_q_summary(result.final_q_upper)} |"
        )
    for result in results:
        print()
        print(f"## Layers Row {result.row} B={result.cap_bits} Bucket={result.bucket_bits}")
        print()
        print("| step | states | weight | transitions | merges | row prunes | Q-upper |")
        print("|---:|---:|---:|---:|---:|---:|---|")
        for layer in selected_layers(result.layers, every=layer_every):
            print(
                f"| {layer.step} | {layer.states} | {layer.weight} | "
                f"{layer.transitions} | {layer.merges} | {layer.row_prunes} | "
                f"{format_q_summary(layer.q_upper)} |"
            )


def parse_thresholds(values: list[float] | None) -> tuple[float, ...]:
    """Return sorted unique Q thresholds."""
    return tuple(sorted(set(values or [1.0, 2.0, 3.0, 5.0, 7.0])))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--cap-bits", action="append", type=int)
    parser.add_argument("--bucket-bits", action="append", type=int)
    parser.add_argument("--threshold", action="append", type=float)
    parser.add_argument("--max-states", type=int)
    parser.add_argument("--layer-every", type=int, default=10)
    parser.add_argument("--progress-every-layer", type=int, default=0)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    rows = tuple(args.row or [(89, 56)])
    cap_bits_values = tuple(sorted(set(args.cap_bits or [20])))
    bucket_bits_values = tuple(sorted(set(args.bucket_bits or [12])))
    thresholds = parse_thresholds(args.threshold)
    if any(cap_bits <= 0 for cap_bits in cap_bits_values):
        raise SystemExit("--cap-bits must be positive")
    if any(bucket_bits < 0 for bucket_bits in bucket_bits_values):
        raise SystemExit("--bucket-bits must be nonnegative")
    if args.max_states is not None and args.max_states <= 0:
        raise SystemExit("--max-states must be positive")
    if args.progress_every_layer < 0:
        raise SystemExit("--progress-every-layer must be nonnegative")

    results = tuple(
        count_augmented_states(
            row=row,
            cap_bits=cap_bits,
            bucket_bits=bucket_bits,
            thresholds=thresholds,
            max_states=args.max_states,
            progress_every_layer=args.progress_every_layer,
        )
        for row in rows
        for cap_bits in cap_bits_values
        for bucket_bits in bucket_bits_values
    )
    if args.output is None:
        print_report(results, layer_every=args.layer_every)
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w") as handle, contextlib.redirect_stdout(handle):
            print_report(results, layer_every=args.layer_every)
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
