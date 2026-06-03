"""Adversarial AB-floor search over actual integer trajectory windows."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import heapq
import random
from collections import Counter
from dataclasses import dataclass
from math import log2
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import (
    PairwiseNearReturn,
    accelerated_integer_excursion,
    centered_log_walk_range,
    minimum_reciprocal_prefix_weight,
)
from collatz.colorint import ColInt
from collatz.cycles import (
    boundary_run_pairs,
    cycle_denominator,
    one_count,
    uniform_ab_parity_vector,
)
from tools.probe_hercher_affine_pressure import record_for_word
from tools.survey_integer_near_cycles import (
    BitScan,
    parse_bit_scan,
    parse_row,
    seeds_for_scan,
)


@dataclass(frozen=True)
class ModularTraceSummary:
    """Small modular/color summary for one traced integer window."""

    color_counts: tuple[tuple[str, int], ...]
    transition_counts: tuple[tuple[str, int], ...]
    local_minimum_color_counts: tuple[tuple[str, int], ...]
    green_share: float
    red_share: float
    blue_share: float
    white_share: float
    black_share: float
    local_minimum_mod6: tuple[tuple[int, int], ...]
    local_minimum_mod9: tuple[tuple[int, int], ...]


@dataclass(frozen=True)
class TraceFloorCandidate:
    """One actual trajectory window ranked as an AB-floor adversary."""

    seed: int
    row: tuple[int, int]
    near_return: PairwiseNearReturn
    word: tuple[int, ...]
    ab_floor_ratio: float
    ab_hamming_distance: int
    height_bits: float
    log_range_bits: float
    local_minima: int
    max_one_run: int
    max_zero_run: int
    local_load: float
    spread: float
    effective_ratio: float
    top_share: float
    additive_pressure: float
    modular: ModularTraceSummary

    @property
    def relative_gap(self) -> float:
        """Return endpoint relative gap."""
        return self.near_return.relative_distance

    @property
    def return_bits(self) -> float:
        """Return scale-normalized endpoint return quality."""
        return self.near_return.return_bits


@dataclass(frozen=True)
class RowTraceResult:
    """Adversarial trace envelope for one target row."""

    row: tuple[int, int]
    seen: int
    eligible: int
    matched: int
    candidates: tuple[TraceFloorCandidate, ...]
    floor_profile: tuple[float, ...]


def compact_counter(counter: Counter, *, top: int | None = None) -> tuple[tuple[str, int], ...]:
    """Return stable sorted counter items, optionally truncated by frequency."""
    items = sorted(counter.items(), key=lambda item: (-item[1], str(item[0])))
    if top is not None:
        items = items[:top]
    return tuple((str(key), int(value)) for key, value in items)


def local_minimum_offsets(word: tuple[int, ...]) -> tuple[int, ...]:
    """Return linear offsets where a one-run starts after a zero-run."""
    offsets = []
    previous = 0
    for index, bit in enumerate(word):
        if bit == 1 and (index == 0 or previous == 0):
            offsets.append(index)
        previous = bit
    return tuple(offsets)


def modular_trace_summary(values: tuple[int, ...], word: tuple[int, ...]) -> ModularTraceSummary:
    """Return modular/color diagnostics for the start values of a traced window."""
    step_values = values[:-1]
    colors = tuple(ColInt.color(value) for value in step_values)
    color_counts = Counter(colors)
    transition_counts = Counter(
        f"{left}->{right}" for left, right in zip(colors, colors[1:], strict=False)
    )

    local_values = tuple(step_values[index] for index in local_minimum_offsets(word))
    local_colors = Counter(ColInt.color(value) for value in local_values)
    local_mod6 = Counter(value % 6 for value in local_values)
    local_mod9 = Counter(value % 9 for value in local_values)

    total = len(step_values) or 1
    return ModularTraceSummary(
        color_counts=compact_counter(color_counts),
        transition_counts=compact_counter(transition_counts, top=8),
        local_minimum_color_counts=compact_counter(local_colors),
        green_share=sum(ColInt.isgreen(value) for value in step_values) / total,
        red_share=sum(ColInt.isred(value) for value in step_values) / total,
        blue_share=sum(ColInt.isblue(value) for value in step_values) / total,
        white_share=sum(ColInt.iswhite(value) for value in step_values) / total,
        black_share=sum(ColInt.isblack(value) for value in step_values) / total,
        local_minimum_mod6=tuple(sorted(local_mod6.items())),
        local_minimum_mod9=tuple(sorted(local_mod9.items())),
    )


def best_rotation_hamming(word: tuple[int, ...], ab_word: tuple[int, ...]) -> int:
    """Return minimum Hamming distance to a rotation of the AB word."""
    return min(
        sum(bit != ab_bit for bit, ab_bit in zip(word, rotated, strict=True))
        for rotated in (
            ab_word[shift:] + ab_word[:shift] for shift in range(len(ab_word))
        )
    )


def candidate_for_window(
    *,
    seed: int,
    values: tuple[int, ...],
    left_index: int,
    row: tuple[int, int],
    ab_word: tuple[int, ...],
    ab_weight: float,
) -> TraceFloorCandidate | None:
    """Return a candidate for one concrete window, if it has positive denominator."""
    length, odd_steps = row
    right_index = left_index + length
    word = tuple(value & 1 for value in values[left_index:right_index])
    if one_count(word) != odd_steps or cycle_denominator(word) <= 0:
        return None

    window_values = values[left_index : right_index + 1]
    near_return = PairwiseNearReturn(
        left_index=left_index,
        right_index=right_index,
        left_value=values[left_index],
        right_value=values[right_index],
    )
    affine_record = record_for_word(word)
    run_pairs = boundary_run_pairs(word)
    return TraceFloorCandidate(
        seed=seed,
        row=row,
        near_return=near_return,
        word=word,
        ab_floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
        ab_hamming_distance=best_rotation_hamming(word, ab_word),
        height_bits=log2(max(window_values)),
        log_range_bits=centered_log_walk_range(word),
        local_minima=len(run_pairs),
        max_one_run=max((one_run for one_run, _ in run_pairs), default=0),
        max_zero_run=max((zero_run for _, zero_run in run_pairs), default=0),
        local_load=affine_record.local_minimum_load,
        spread=affine_record.local_profile_spread,
        effective_ratio=affine_record.forcing_effective_ratio,
        top_share=affine_record.forcing_top_share,
        additive_pressure=affine_record.additive_pressure,
        modular=modular_trace_summary(window_values, word),
    )


def candidate_key(candidate: TraceFloorCandidate) -> tuple[float, float, float, float]:
    """Return adversarial ordering key."""
    return (
        candidate.ab_floor_ratio,
        candidate.return_bits,
        -candidate.relative_gap,
        candidate.height_bits,
    )


def retain_candidate(
    heap: list[tuple[tuple[float, float, float, float], int, TraceFloorCandidate]],
    candidate: TraceFloorCandidate,
    *,
    limit: int,
    index: int,
) -> None:
    """Retain bounded top candidates by AB-floor adversary score."""
    entry = (candidate_key(candidate), index, candidate)
    if len(heap) < limit:
        heapq.heappush(heap, entry)
    elif entry[0] > heap[0][0]:
        heapq.heapreplace(heap, entry)


def scan_seed_for_row(
    seed: int,
    *,
    row: tuple[int, int],
    max_steps: int,
    floor_bits: int | None,
    ab_word: tuple[int, ...],
    ab_weight: float,
    min_return_bits: float | None,
    min_local_minima: int | None,
    max_local_minima: int | None,
) -> tuple[TraceFloorCandidate | None, bool]:
    """Return the highest-AB-floor window for one seed and target row."""
    stop_below = (1 << floor_bits) if floor_bits is not None else None
    values, _returned = accelerated_integer_excursion(
        seed,
        max_steps=max_steps,
        stop_below=stop_below,
    )
    length, _odd_steps = row
    if len(values) <= length:
        return None, False

    best: TraceFloorCandidate | None = None
    for left_index in range(len(values) - length):
        candidate = candidate_for_window(
            seed=seed,
            values=values,
            left_index=left_index,
            row=row,
            ab_word=ab_word,
            ab_weight=ab_weight,
        )
        if candidate is None:
            continue
        if min_return_bits is not None and candidate.return_bits < min_return_bits:
            continue
        if min_local_minima is not None and candidate.local_minima < min_local_minima:
            continue
        if max_local_minima is not None and candidate.local_minima > max_local_minima:
            continue
        if best is None or candidate_key(candidate) > candidate_key(best):
            best = candidate
    return best, True


def scan_row(
    scans: tuple[BitScan, ...],
    *,
    row: tuple[int, int],
    max_steps: int,
    floor_bits: int | None,
    min_return_bits: float | None,
    min_local_minima: int | None,
    max_local_minima: int | None,
    top: int,
    odd_only: bool,
    rng: random.Random,
) -> RowTraceResult:
    """Return top traced AB-floor candidates for one row."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    seen = 0
    eligible = 0
    matched = 0
    floor_profile: list[float] = []
    heap: list[tuple[tuple[float, float, float, float], int, TraceFloorCandidate]] = []
    retain_index = 0
    for scan in scans:
        for seed in seeds_for_scan(scan, odd_only=odd_only, rng=rng):
            seen += 1
            candidate, seed_eligible = scan_seed_for_row(
                seed,
                row=row,
                max_steps=max_steps,
                floor_bits=floor_bits,
                ab_word=ab_word,
                ab_weight=ab_weight,
                min_return_bits=min_return_bits,
                min_local_minima=min_local_minima,
                max_local_minima=max_local_minima,
            )
            eligible += int(seed_eligible)
            if candidate is None:
                continue
            matched += 1
            floor_profile.append(candidate.ab_floor_ratio)
            retain_candidate(heap, candidate, limit=top, index=retain_index)
            retain_index += 1

    candidates = tuple(
        candidate for _key, _index, candidate in sorted(heap, reverse=True)
    )
    return RowTraceResult(
        row=row,
        seen=seen,
        eligible=eligible,
        matched=matched,
        candidates=candidates,
        floor_profile=tuple(floor_profile),
    )


def range_text(values: Iterable[float], *, digits: int = 3) -> str:
    """Return min/median/max text."""
    ordered = sorted(values)
    if not ordered:
        return "-"
    return f"{ordered[0]:.{digits}f}/{median(ordered):.{digits}f}/{ordered[-1]:.{digits}f}"


def quantile_text(values: tuple[float, ...]) -> str:
    """Return compact q0/q50/q90/q100 text."""
    if not values:
        return "-"
    ordered = sorted(values)

    def nearest(fraction: float) -> float:
        index = round(fraction * (len(ordered) - 1))
        return ordered[index]

    return (
        f"q0={nearest(0):.3f} q50={nearest(0.5):.3f} "
        f"q90={nearest(0.9):.3f} q100={nearest(1):.3f}"
    )


def pair_text(items: tuple[tuple[object, int], ...], *, limit: int = 5) -> str:
    """Return compact counter text."""
    return ", ".join(f"{key}:{value}" for key, value in items[:limit]) or "-"


def word_text(word: tuple[int, ...], *, limit: int = 48) -> str:
    """Return compact word text."""
    text = "".join(str(bit) for bit in word)
    return text if len(text) <= limit else text[:limit] + "..."


def print_report(
    results: tuple[RowTraceResult, ...],
    *,
    scans: tuple[BitScan, ...],
    min_return_bits: float | None,
    min_local_minima: int | None,
    max_local_minima: int | None,
) -> None:
    """Print a markdown adversarial trace report."""
    print("# Adversarial Integer Trace AB-Floor Probe")
    print()
    scan_specs = ", ".join(
        f"{scan.min_bits}:{scan.max_bits}:{scan.samples or 'all'}" for scan in scans
    )
    print(f"scan specs: {scan_specs}")
    filters = []
    if min_return_bits is not None:
        filters.append(f"return_bits >= {min_return_bits:g}")
    if min_local_minima is not None:
        filters.append(f"m >= {min_local_minima}")
    if max_local_minima is not None:
        filters.append(f"m <= {max_local_minima}")
    print("filters:", ", ".join(filters) if filters else "none")
    print()
    print("## Row Envelope")
    print()
    print("| row | seeds | eligible | matched | traced AB-floor profile | top floor |")
    print("|---:|---:|---:|---:|---|---:|")
    for result in results:
        top_floor = result.candidates[0].ab_floor_ratio if result.candidates else 0.0
        print(
            f"| ({result.row[0]},{result.row[1]}) | {result.seen} | "
            f"{result.eligible} | {result.matched} | "
            f"{quantile_text(result.floor_profile)} | {top_floor:.3f} |"
        )

    print()
    print("## Top Traced Candidates")
    print()
    print(
        "| row | rank | seed | left | right | floor | return bits | rel gap | height bits | "
        "m | max runs | load | E/m | top share | colors | local colors | word |"
    )
    print(
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---|---|---|"
    )
    for result in results:
        for rank, candidate in enumerate(result.candidates, start=1):
            print(
                f"| ({result.row[0]},{result.row[1]}) | {rank} | {candidate.seed} | "
                f"{candidate.near_return.left_value} | {candidate.near_return.right_value} | "
                f"{candidate.ab_floor_ratio:.3f} | {candidate.return_bits:.3f} | "
                f"{candidate.relative_gap:.3g} | {candidate.height_bits:.1f} | "
                f"{candidate.local_minima} | {candidate.max_one_run}/{candidate.max_zero_run} | "
                f"{candidate.local_load:.3f} | {candidate.effective_ratio:.3f} | "
                f"{candidate.top_share:.3f} | "
                f"{pair_text(candidate.modular.color_counts, limit=4)} | "
                f"{pair_text(candidate.modular.local_minimum_color_counts, limit=4)} | "
                f"`{word_text(candidate.word)}` |"
            )

    print()
    print("## Modular Detail")
    print()
    print(
        "| row | rank | green | red | blue | white | black | local mod6 | "
        "local mod9 | top transitions |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---|---|---|")
    for result in results:
        for rank, candidate in enumerate(result.candidates, start=1):
            modular = candidate.modular
            print(
                f"| ({result.row[0]},{result.row[1]}) | {rank} | "
                f"{modular.green_share:.3f} | {modular.red_share:.3f} | "
                f"{modular.blue_share:.3f} | {modular.white_share:.3f} | "
                f"{modular.black_share:.3f} | "
                f"{pair_text(modular.local_minimum_mod6)} | "
                f"{pair_text(modular.local_minimum_mod9)} | "
                f"{pair_text(modular.transition_counts, limit=6)} |"
            )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI options."""
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if args.floor_bits is not None and args.floor_bits < 0:
        raise SystemExit("--floor-bits must be non-negative")
    if args.min_return_bits is not None and args.min_return_bits < 0:
        raise SystemExit("--min-return-bits must be non-negative")
    if args.min_local_minima is not None and args.min_local_minima < 0:
        raise SystemExit("--min-local-minima must be non-negative")
    if args.max_local_minima is not None and args.max_local_minima < 0:
        raise SystemExit("--max-local-minima must be non-negative")
    if (
        args.min_local_minima is not None
        and args.max_local_minima is not None
        and args.min_local_minima > args.max_local_minima
    ):
        raise SystemExit("--min-local-minima cannot exceed --max-local-minima")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan", action="append", type=parse_bit_scan)
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--max-steps", type=int, default=2_000)
    parser.add_argument("--floor-bits", type=int)
    parser.add_argument("--min-return-bits", type=float)
    parser.add_argument("--min-local-minima", type=int)
    parser.add_argument("--max-local-minima", type=int)
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--include-even", action="store_true")
    parser.add_argument("--seed", type=int, default=20260603)
    args = parser.parse_args()
    validate_args(args)

    scans = tuple(args.scan or (BitScan(20, 24, samples=5_000),))
    rows = tuple(args.row or ((65, 41),))
    rng = random.Random(args.seed)
    results = tuple(
        scan_row(
            scans,
            row=row,
            max_steps=args.max_steps,
            floor_bits=args.floor_bits,
            min_return_bits=args.min_return_bits,
            min_local_minima=args.min_local_minima,
            max_local_minima=args.max_local_minima,
            top=args.top,
            odd_only=not args.include_even,
            rng=rng,
        )
        for row in rows
    )
    print_report(
        results,
        scans=scans,
        min_return_bits=args.min_return_bits,
        min_local_minima=args.min_local_minima,
        max_local_minima=args.max_local_minima,
    )


if __name__ == "__main__":
    main()
