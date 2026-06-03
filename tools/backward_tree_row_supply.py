"""Beam-search accelerated reverse trees for target row supply."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from math import log2

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.maps import accelerated_collatz_step
from tools.beam_search_row_supply import parse_bit_range, random_seed_in_bits
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class ReverseState:
    """One reverse-tree path from ``current`` forward to ``terminal``."""

    current: int
    terminal: int
    depth: int
    odd_steps: int
    min_value: int
    reverse_bits: tuple[int, ...]

    @property
    def relative_endpoint_gap(self) -> float:
        """Return endpoint gap relative to the smaller endpoint."""
        return abs(self.current - self.terminal) / min(self.current, self.terminal)

    @property
    def return_bits(self) -> float:
        """Return ``-log2(relative endpoint gap)``."""
        gap = self.relative_endpoint_gap
        if gap == 0:
            return float("inf")
        return -log2(gap)

    @property
    def scale_drift_bits(self) -> float:
        """Return absolute log2 scale drift between current start and terminal."""
        return abs(log2(self.current) - log2(self.terminal))

    @property
    def word(self) -> tuple[int, ...]:
        """Return the forward parity word for this reverse path."""
        return tuple(reversed(self.reverse_bits))


@dataclass(frozen=True)
class StateScore:
    """One reverse state with target-row progress diagnostics."""

    state: ReverseState
    best_progress: float
    best_prefix_error: float
    best_remaining_odd_pressure: float
    hit_row: tuple[int, int] | None

    @property
    def sort_key(self) -> tuple[float, float, float, float, float, float]:
        """Return descending sort coordinates for beam retention."""
        hit = 1.0 if self.hit_row is not None else 0.0
        q_bits = self.state.return_bits if self.hit_row is not None else -1.0
        return (
            hit,
            q_bits,
            self.best_progress,
            -self.best_remaining_odd_pressure,
            -self.state.scale_drift_bits,
            -self.best_prefix_error,
        )


def reverse_children(state: ReverseState) -> tuple[ReverseState, ...]:
    """Return accelerated reverse children with branch parity bits."""
    children = [
        ReverseState(
            current=2 * state.current,
            terminal=state.terminal,
            depth=state.depth + 1,
            odd_steps=state.odd_steps,
            min_value=state.min_value,
            reverse_bits=(*state.reverse_bits, 0),
        )
    ]
    numerator = 2 * state.current - 1
    if numerator % 3 == 0:
        odd_parent = numerator // 3
        children.append(
            ReverseState(
                current=odd_parent,
                terminal=state.terminal,
                depth=state.depth + 1,
                odd_steps=state.odd_steps + 1,
                min_value=min(state.min_value, odd_parent),
                reverse_bits=(*state.reverse_bits, 1),
            )
        )
    return tuple(children)


def forward_endpoint(start: int, word: tuple[int, ...]) -> int:
    """Apply a known parity word from ``start`` and return the endpoint."""
    value = start
    for bit in word:
        if value & 1 != bit:
            raise ValueError("word does not match start parity")
        value = accelerated_collatz_step(value)
    return value


def target_feasible(state: ReverseState, row: tuple[int, int]) -> bool:
    """Return whether this partial state can still complete the target row."""
    length, odd_steps = row
    remaining = length - state.depth
    if remaining < 0:
        return False
    if state.odd_steps > odd_steps:
        return False
    return state.odd_steps + remaining >= odd_steps


def progress_error(state: ReverseState, row: tuple[int, int]) -> tuple[float, float]:
    """Return row progress and odd-ratio error for one target row."""
    length, odd_steps = row
    if state.depth == 0:
        return 0.0, 1.0
    return state.depth / length, abs(state.odd_steps / state.depth - odd_steps / length)


def remaining_odd_pressure(state: ReverseState, row: tuple[int, int]) -> float:
    """Return odd share still needed to complete a feasible target row."""
    length, odd_steps = row
    remaining_depth = length - state.depth
    remaining_odds = odd_steps - state.odd_steps
    if remaining_depth == 0:
        return 0.0
    return remaining_odds / remaining_depth


def score_state(state: ReverseState, target_rows: tuple[tuple[int, int], ...]) -> StateScore:
    """Score one reverse state against target rows."""
    best_progress = 0.0
    best_error = 1.0
    best_pressure = 1.0
    hit_row = None
    for row in target_rows:
        if not target_feasible(state, row):
            continue
        progress, error = progress_error(state, row)
        pressure = remaining_odd_pressure(state, row)
        if (progress, -pressure, -error) > (best_progress, -best_pressure, -best_error):
            best_progress = progress
            best_error = error
            best_pressure = pressure
        if state.depth == row[0] and state.odd_steps == row[1]:
            hit_row = row
    return StateScore(
        state=state,
        best_progress=best_progress,
        best_prefix_error=best_error,
        best_remaining_odd_pressure=best_pressure,
        hit_row=hit_row,
    )


def dedupe_top(scores: list[StateScore], *, limit: int) -> list[StateScore]:
    """Return top unique states."""
    by_key = {(score.state.current, score.state.terminal): score for score in scores}
    return sorted(by_key.values(), key=lambda score: score.sort_key, reverse=True)[:limit]


def initial_states(
    *,
    terminal_count: int,
    min_bits: int,
    max_bits: int,
    floor_bits: int,
    terminals: tuple[int, ...] = (),
    rng: random.Random,
) -> tuple[ReverseState, ...]:
    """Return random terminal roots for reverse search."""
    floor = 1 << floor_bits
    states = []
    for terminal in terminals:
        if terminal < floor:
            continue
        states.append(
            ReverseState(
                current=terminal,
                terminal=terminal,
                depth=0,
                odd_steps=0,
                min_value=terminal,
                reverse_bits=(),
            )
        )
    while len(states) < terminal_count:
        terminal = random_seed_in_bits(min_bits, max_bits, rng)
        if terminal >= floor:
            states.append(
                ReverseState(
                    current=terminal,
                    terminal=terminal,
                    depth=0,
                    odd_steps=0,
                    min_value=terminal,
                    reverse_bits=(),
                )
            )
    return tuple(states)


def backward_beam_search(
    *,
    target_rows: tuple[tuple[int, int], ...],
    terminal_count: int,
    min_bits: int,
    max_bits: int,
    floor_bits: int,
    max_depth: int,
    beam_size: int,
    terminals: tuple[int, ...] = (),
    max_scale_drift_bits: float | None = None,
    verbose: bool = True,
    rng: random.Random,
) -> list[StateScore]:
    """Run constrained reverse-tree beam search."""
    floor = 1 << floor_bits
    states = initial_states(
        terminal_count=terminal_count,
        min_bits=min_bits,
        max_bits=max_bits,
        floor_bits=floor_bits,
        terminals=terminals,
        rng=rng,
    )
    scores = [score_state(state, target_rows) for state in states]
    beam = dedupe_top(scores, limit=beam_size)
    if verbose:
        print_round(0, beam)
    for depth in range(1, max_depth + 1):
        candidates = []
        for score in beam:
            for child in reverse_children(score.state):
                if child.min_value < floor:
                    continue
                if (
                    max_scale_drift_bits is not None
                    and child.scale_drift_bits > max_scale_drift_bits
                ):
                    continue
                if not any(target_feasible(child, row) for row in target_rows):
                    continue
                candidates.append(score_state(child, target_rows))
        if not candidates:
            break
        beam = dedupe_top(candidates, limit=beam_size)
        if verbose and (
            depth == 1 or depth == max_depth or depth % max(1, max_depth // 10) == 0
        ):
            print_round(depth, beam)
    return beam


def print_round(depth: int, beam: list[StateScore]) -> None:
    """Print compact progress for one reverse depth."""
    best = beam[0]
    hit = "-" if best.hit_row is None else f"({best.hit_row[0]},{best.hit_row[1]})"
    print(
        f"depth {depth}: current_bits={log2(best.state.current):.1f} "
        f"terminal_bits={log2(best.state.terminal):.1f} "
        f"scale_drift={best.state.scale_drift_bits:.3f} "
        f"odd={best.state.odd_steps} progress={best.best_progress:.4f} "
        f"prefix_error={best.best_prefix_error:.5f} "
        f"odd_pressure={best.best_remaining_odd_pressure:.3f} "
        f"Q={best.state.return_bits:.3f} "
        f"hit={hit}"
    )


def print_results(beam: list[StateScore], *, top: int) -> None:
    """Print final reverse states."""
    print()
    print(
        "| start | end | depth | u | progress | prefix error | scale drift | "
        "odd pressure | Q bits | hit row | min bits |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for score in beam[:top]:
        state = score.state
        hit = "-" if score.hit_row is None else f"({score.hit_row[0]},{score.hit_row[1]})"
        print(
            f"| {state.current} | {state.terminal} | {state.depth} | {state.odd_steps} | "
            f"{score.best_progress:.4f} | {score.best_prefix_error:.5f} | "
            f"{state.scale_drift_bits:.3f} | {score.best_remaining_odd_pressure:.3f} | "
            f"{state.return_bits:.3f} | {hit} | "
            f"{log2(state.min_value):.1f} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--terminal-bits", type=parse_bit_range, default=(61, 90))
    parser.add_argument("--terminal", action="append", type=int, default=[])
    parser.add_argument("--terminal-count", type=int, default=128)
    parser.add_argument("--floor-bits", type=int, default=60)
    parser.add_argument("--max-depth", type=int, default=1000)
    parser.add_argument(
        "--max-scale-drift-bits",
        type=float,
        help="Prune reverse paths once |log2(start)-log2(terminal)| exceeds this value.",
    )
    parser.add_argument("--beam-size", type=int, default=128)
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--random-seed", type=int, default=20260531)
    args = parser.parse_args()

    min_bits, max_bits = args.terminal_bits
    if args.terminal_count <= 0 or args.max_depth < 0 or args.beam_size <= 0:
        raise SystemExit("--terminal-count, --max-depth, and --beam-size must be positive")
    if args.floor_bits < 0:
        raise SystemExit("--floor-bits must be non-negative")

    print("# Backward Tree Row-Supply Beam")
    print()
    print(f"target_rows: {tuple(args.row)}")
    print(f"terminal_bits: {min_bits}:{max_bits}")
    print(f"explicit_terminals: {tuple(args.terminal)}")
    print(f"terminal_count: {args.terminal_count}")
    print(f"floor_bits: {args.floor_bits}")
    print(f"max_depth: {args.max_depth}")
    print(f"max_scale_drift_bits: {args.max_scale_drift_bits}")
    print()
    beam = backward_beam_search(
        target_rows=tuple(args.row),
        terminal_count=args.terminal_count,
        min_bits=min_bits,
        max_bits=max_bits,
        floor_bits=args.floor_bits,
        max_depth=args.max_depth,
        beam_size=args.beam_size,
        terminals=tuple(args.terminal),
        max_scale_drift_bits=args.max_scale_drift_bits,
        rng=random.Random(args.random_seed),
    )
    print_results(beam, top=args.top)


if __name__ == "__main__":
    main()
