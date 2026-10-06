"""Probe long cycle candidates with combined floor/cokernel objectives."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import heapq
import random
from dataclasses import dataclass
from math import log2
from time import perf_counter
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import centered_log_walk_range, minimum_reciprocal_prefix_weight
from collatz.cycles import (
    boundary_run_pairs,
    canonical_parity_vector,
    cycle_denominator,
    uniform_ab_parity_vector,
)
from tools.probe_cycle_candidate_frontier import pareto_frontier, pressure_score
from tools.probe_cycle_obstructions import factor_string
from tools.probe_floor_cokernel import (
    FloorCokernelRecord,
    as_word,
    floor_cokernel_records,
    parse_row,
    sampled_fixed_row_words,
)


@dataclass(frozen=True)
class FloorCapSummary:
    """Best absorption retained under one floor-loss cap."""

    loss_cap_bits: float
    count: int
    best_absorption: FloorCokernelRecord | None


@dataclass(frozen=True)
class StreamResult:
    """Summary for one candidate-generation stream."""

    label: str
    generated: int
    unique: int
    elapsed_seconds: float
    best_pressure: FloorCokernelRecord | None
    best_floor: FloorCokernelRecord | None
    best_absorption: FloorCokernelRecord | None
    pareto: tuple[FloorCokernelRecord, ...]
    floor_caps: tuple[FloorCapSummary, ...]


def pressure_key(
    record: FloorCokernelRecord,
    *,
    denominator_bits: float,
) -> tuple[float, float, float]:
    """Return ordering key for combined-objective candidates."""
    return (
        pressure_score(record, denominator_bits=denominator_bits),
        record.absorbed_bits,
        record.floor_ratio,
    )


def factor_display(value: int) -> str:
    """Return compact denominator factor text."""
    return factor_string(value) if value.bit_length() <= 64 else f"{value.bit_length()} bits"


def swap_random_one_zero(word: tuple[int, ...], *, rng: random.Random) -> tuple[int, ...]:
    """Return one fixed-weight random one/zero swap."""
    ones = [index for index, bit in enumerate(word) if bit]
    zeros = [index for index, bit in enumerate(word) if not bit]
    if not ones or not zeros:
        return word
    bits = list(word)
    one_index = rng.choice(ones)
    zero_index = rng.choice(zeros)
    bits[one_index] = 0
    bits[zero_index] = 1
    return tuple(bits)


def mutate_word(
    word: tuple[int, ...],
    *,
    swaps: int,
    rng: random.Random,
    canonical: bool,
) -> tuple[int, ...]:
    """Return a fixed-weight mutated word."""
    candidate = word
    for _ in range(swaps):
        candidate = swap_random_one_zero(candidate, rng=rng)
    return canonical_parity_vector(candidate) if canonical else candidate


def random_words(
    *,
    length: int,
    odd_steps: int,
    samples: int,
    rng: random.Random,
) -> tuple[tuple[int, ...], ...]:
    """Return uniformly sampled fixed-row words."""
    return sampled_fixed_row_words(length, odd_steps, samples=samples, rng=rng)


def ab_shell_words(
    *,
    ab_word: tuple[int, ...],
    samples: int,
    swaps: int,
    rng: random.Random,
    canonical: bool,
) -> tuple[tuple[int, ...], ...]:
    """Return random mutations around the AB word."""
    return tuple(
        mutate_word(ab_word, swaps=swaps, rng=rng, canonical=canonical) for _ in range(samples)
    )


def retain_top_records(
    records: Iterable[FloorCokernelRecord],
    *,
    limit: int,
    denominator_bits: float,
) -> tuple[FloorCokernelRecord, ...]:
    """Return top records by combined pressure key."""
    if limit <= 0:
        return ()
    heap: list[tuple[tuple[float, float, float], int, FloorCokernelRecord]] = []
    for index, record in enumerate(records):
        key = pressure_key(record, denominator_bits=denominator_bits)
        entry = (key, index, record)
        if len(heap) < limit:
            heapq.heappush(heap, entry)
        elif key > heap[0][0]:
            heapq.heapreplace(heap, entry)
    return tuple(record for _, _, record in sorted(heap, reverse=True))


def frontier_pool(
    records: tuple[FloorCokernelRecord, ...],
    *,
    denominator_bits: float,
    limit: int,
    floor_caps: tuple[float, ...] = (),
) -> tuple[FloorCokernelRecord, ...]:
    """Return a bounded candidate pool likely to contain useful Pareto points."""
    if len(records) <= limit:
        return records
    selected = set(retain_top_records(records, limit=limit, denominator_bits=denominator_bits))
    selected.update(sorted(records, key=lambda record: record.floor_ratio, reverse=True)[:limit])
    selected.update(
        sorted(
            records,
            key=lambda record: (record.absorbed_bits, record.floor_ratio),
            reverse=True,
        )[:limit]
    )
    for cap in floor_caps:
        floor_threshold = 2.0 ** (-cap)
        retained = tuple(record for record in records if record.floor_ratio >= floor_threshold)
        selected.update(
            sorted(
                retained,
                key=lambda record: (record.absorbed_bits, record.floor_ratio),
                reverse=True,
            )[:limit]
        )
    return tuple(selected)


def run_pair_summary(word: tuple[int, ...], *, limit: int = 4) -> str:
    """Return compact local-minimum block summary."""
    pairs = boundary_run_pairs(word)
    if not pairs:
        return "-"
    alphabet = sorted(set(pairs))
    text = ",".join(f"{ones}:{zeros}" for ones, zeros in alphabet[:limit])
    return text + (",..." if len(alphabet) > limit else "")


def study_summary(record: FloorCokernelRecord) -> str:
    """Return compact sequence-structure fields for studying a candidate."""
    pairs = boundary_run_pairs(record.word)
    extra_zeros = (len(record.word) - sum(record.word)) - len(pairs)
    return (
        f"blocks={len(pairs)} "
        f"+0={extra_zeros} "
        f"range={centered_log_walk_range(record.word):.2f} "
        f"alphabet={run_pair_summary(record.word)}"
    )


def floor_cap_summaries(
    records: tuple[FloorCokernelRecord, ...],
    *,
    caps: tuple[float, ...],
) -> tuple[FloorCapSummary, ...]:
    """Return best absorption under each floor-loss cap."""
    summaries = []
    for cap in caps:
        floor_threshold = 2.0 ** (-cap)
        retained = tuple(record for record in records if record.floor_ratio >= floor_threshold)
        best = (
            max(retained, key=lambda record: (record.absorbed_bits, record.floor_ratio))
            if retained
            else None
        )
        summaries.append(
            FloorCapSummary(loss_cap_bits=cap, count=len(retained), best_absorption=best)
        )
    return tuple(summaries)


def score_words(
    words: Iterable[tuple[int, ...]],
    *,
    denominator: int,
    ab_weight: float,
    unique: bool,
) -> tuple[int, tuple[FloorCokernelRecord, ...]]:
    """Score candidate words, optionally deduplicating by canonical necklace."""
    generated = 0
    if unique:
        seen: set[tuple[int, ...]] = set()
        retained_words = []
        for word in words:
            generated += 1
            canonical = canonical_parity_vector(word)
            if canonical in seen:
                continue
            seen.add(canonical)
            retained_words.append(canonical)
        return generated, floor_cokernel_records(
            retained_words,
            denominator=denominator,
            ab_weight=ab_weight,
        )
    retained = []
    for word in words:
        generated += 1
        retained.append(word)
    return generated, floor_cokernel_records(retained, denominator=denominator, ab_weight=ab_weight)


def summarize_stream(
    label: str,
    records: tuple[FloorCokernelRecord, ...],
    *,
    generated: int,
    elapsed_seconds: float,
    denominator_bits: float,
    pareto_limit: int,
    floor_caps: tuple[float, ...],
) -> StreamResult:
    """Return summary of one stream's records."""
    if not records:
        return StreamResult(label, generated, 0, elapsed_seconds, None, None, None, (), ())
    pareto_candidates = frontier_pool(
        records,
        denominator_bits=denominator_bits,
        limit=max(pareto_limit * 20, 100),
        floor_caps=floor_caps,
    )
    pareto = pareto_frontier(pareto_candidates, denominator_bits=denominator_bits)
    return StreamResult(
        label=label,
        generated=generated,
        unique=len(records),
        elapsed_seconds=elapsed_seconds,
        best_pressure=max(
            records,
            key=lambda record: pressure_key(record, denominator_bits=denominator_bits),
        ),
        best_floor=max(records, key=lambda record: record.floor_ratio),
        best_absorption=max(records, key=lambda record: (record.absorbed_bits, record.floor_ratio)),
        pareto=retain_top_records(
            pareto,
            limit=pareto_limit,
            denominator_bits=denominator_bits,
        ),
        floor_caps=floor_cap_summaries(records, caps=floor_caps),
    )


def run_word_stream(
    label: str,
    words: Iterable[tuple[int, ...]],
    *,
    denominator: int,
    ab_weight: float,
    denominator_bits: float,
    pareto_limit: int,
    unique: bool,
    floor_caps: tuple[float, ...],
) -> StreamResult:
    """Score one finite word stream."""
    start = perf_counter()
    generated, records = score_words(
        words,
        denominator=denominator,
        ab_weight=ab_weight,
        unique=unique,
    )
    return summarize_stream(
        label,
        records,
        generated=generated,
        elapsed_seconds=perf_counter() - start,
        denominator_bits=denominator_bits,
        pareto_limit=pareto_limit,
        floor_caps=floor_caps,
    )


def beam_search(
    *,
    seeds: tuple[tuple[int, ...], ...],
    denominator: int,
    ab_weight: float,
    denominator_bits: float,
    rounds: int,
    children: int,
    swaps: int,
    width: int,
    pareto_limit: int,
    floor_caps: tuple[float, ...],
    rng: random.Random,
    unique: bool,
) -> StreamResult:
    """Run pressure-ranked mutation beam search."""
    start = perf_counter()
    current = seeds
    generated = 0
    best_records: list[FloorCokernelRecord] = []
    for _ in range(rounds):
        candidates = []
        for word in current:
            candidates.append(word)
            for _ in range(children):
                candidates.append(mutate_word(word, swaps=swaps, rng=rng, canonical=unique))
        generated += len(candidates)
        records = floor_cokernel_records(candidates, denominator=denominator, ab_weight=ab_weight)
        current = tuple(
            record.word
            for record in retain_top_records(
                records,
                limit=width,
                denominator_bits=denominator_bits,
            )
        )
        best_records.extend(records)

    if unique:
        by_word: dict[tuple[int, ...], FloorCokernelRecord] = {}
        for record in best_records:
            by_word.setdefault(record.word, record)
        records_tuple = tuple(by_word.values())
    else:
        records_tuple = tuple(best_records)
    return summarize_stream(
        "beam",
        records_tuple,
        generated=generated,
        elapsed_seconds=perf_counter() - start,
        denominator_bits=denominator_bits,
        pareto_limit=pareto_limit,
        floor_caps=floor_caps,
    )


def format_record(record: FloorCokernelRecord | None, *, denominator_bits: float) -> str:
    """Return compact record display."""
    if record is None:
        return "-"
    word = as_word(record.word)
    if len(word) > 40:
        word = word[:40] + "..."
    return (
        f"floor={record.floor_ratio:.3f} "
        f"abs={record.absorbed_bits:.2f} "
        f"gcd={record.absorbed_gcd} "
        f"pressure={pressure_score(record, denominator_bits=denominator_bits):.2f} "
        f"{study_summary(record)} "
        f"word=`{word}`"
    )


def print_results(
    *,
    length: int,
    odd_steps: int,
    denominator: int,
    results: tuple[StreamResult, ...],
    denominator_bits: float,
) -> None:
    """Print row search results."""
    print()
    print(f"## row ({length},{odd_steps}) D={denominator} factors={factor_display(denominator)}")
    print(
        "| stream | generated | unique | seconds | cand/s | best pressure | "
        "best floor | best absorption | pareto count |"
    )
    print("|---|---:|---:|---:|---:|---|---|---|---:|")
    for result in results:
        rate = result.generated / result.elapsed_seconds if result.elapsed_seconds > 0 else 0.0
        print(
            f"| {result.label} | {result.generated} | {result.unique} | "
            f"{result.elapsed_seconds:.3f} | {rate:.0f} | "
            f"{format_record(result.best_pressure, denominator_bits=denominator_bits)} | "
            f"{format_record(result.best_floor, denominator_bits=denominator_bits)} | "
            f"{format_record(result.best_absorption, denominator_bits=denominator_bits)} | "
            f"{len(result.pareto)} |"
        )
    print()
    print("floor-cap absorption:")
    print("| stream | cap bits | retained | best absorption under cap |")
    print("|---|---:|---:|---|")
    for result in results:
        for cap in result.floor_caps:
            print(
                f"| {result.label} | {cap.loss_cap_bits:g} | {cap.count} | "
                f"{format_record(cap.best_absorption, denominator_bits=denominator_bits)} |"
            )
    print()
    print("top pareto candidates:")
    for result in results:
        for record in result.pareto:
            print(f"- {result.label}: {format_record(record, denominator_bits=denominator_bits)}")


def search_row(
    *,
    length: int,
    odd_steps: int,
    args: argparse.Namespace,
    rng: random.Random,
) -> None:
    """Run configured streams for one row."""
    signed_denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
    if signed_denominator <= 0:
        print(f"\n## row ({length},{odd_steps}) skipped: non-positive denominator")
        return
    denominator = abs(signed_denominator)
    try:
        ab_word = uniform_ab_parity_vector(length, odd_steps)
    except ValueError:
        print(f"\n## row ({length},{odd_steps}) skipped: no AB word")
        return
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    denominator_bits = log2(denominator)

    results = []
    if args.random_samples:
        results.append(
            run_word_stream(
                "random",
                random_words(
                    length=length,
                    odd_steps=odd_steps,
                    samples=args.random_samples,
                    rng=rng,
                ),
                denominator=denominator,
                ab_weight=ab_weight,
                denominator_bits=denominator_bits,
                pareto_limit=args.pareto_limit,
                unique=args.unique,
                floor_caps=tuple(args.floor_cap_bits),
            )
        )
    if args.ab_shell_samples:
        results.append(
            run_word_stream(
                f"ab-shell-{args.ab_shell_swaps}",
                ab_shell_words(
                    ab_word=ab_word,
                    samples=args.ab_shell_samples,
                    swaps=args.ab_shell_swaps,
                    rng=rng,
                    canonical=args.unique,
                ),
                denominator=denominator,
                ab_weight=ab_weight,
                denominator_bits=denominator_bits,
                pareto_limit=args.pareto_limit,
                unique=args.unique,
                floor_caps=tuple(args.floor_cap_bits),
            )
        )
    if args.beam_rounds:
        seed_words = [ab_word]
        if args.beam_seed_random:
            seed_words.extend(
                random_words(
                    length=length,
                    odd_steps=odd_steps,
                    samples=args.beam_seed_random,
                    rng=rng,
                )
            )
        results.append(
            beam_search(
                seeds=tuple(seed_words),
                denominator=denominator,
                ab_weight=ab_weight,
                denominator_bits=denominator_bits,
                rounds=args.beam_rounds,
                children=args.beam_children,
                swaps=args.beam_swaps,
                width=args.beam_width,
                pareto_limit=args.pareto_limit,
                floor_caps=tuple(args.floor_cap_bits),
                rng=rng,
                unique=args.unique,
            )
        )
    print_results(
        length=length,
        odd_steps=odd_steps,
        denominator=denominator,
        results=tuple(results),
        denominator_bits=denominator_bits,
    )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid argument combinations."""
    nonnegative = (
        ("--random-samples", args.random_samples),
        ("--ab-shell-samples", args.ab_shell_samples),
        ("--beam-rounds", args.beam_rounds),
        ("--beam-seed-random", args.beam_seed_random),
    )
    for label, value in nonnegative:
        if value < 0:
            raise SystemExit(f"{label} must be non-negative")
    positive = (
        ("--ab-shell-swaps", args.ab_shell_swaps),
        ("--beam-children", args.beam_children),
        ("--beam-swaps", args.beam_swaps),
        ("--beam-width", args.beam_width),
        ("--pareto-limit", args.pareto_limit),
    )
    for label, value in positive:
        if value <= 0:
            raise SystemExit(f"{label} must be positive")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--seed", type=int, default=20260523)
    parser.add_argument("--random-samples", type=int, default=20_000)
    parser.add_argument("--ab-shell-samples", type=int, default=20_000)
    parser.add_argument("--ab-shell-swaps", type=int, default=8)
    parser.add_argument("--beam-rounds", type=int, default=6)
    parser.add_argument("--beam-children", type=int, default=12)
    parser.add_argument("--beam-swaps", type=int, default=4)
    parser.add_argument("--beam-width", type=int, default=80)
    parser.add_argument("--beam-seed-random", type=int, default=40)
    parser.add_argument("--pareto-limit", type=int, default=8)
    parser.add_argument(
        "--floor-cap-bits",
        action="append",
        type=float,
        default=[1.0, 2.0, 4.0, 8.0],
        help="report best absorption among candidates with floor_ratio >= 2^-cap",
    )
    parser.add_argument("--unique", action="store_true")
    args = parser.parse_args()
    validate_args(args)

    rows = args.row or [(233, 147), (317, 200), (401, 253), (485, 306)]
    rng = random.Random(args.seed)
    print("# Cycle Frontier Search")
    print()
    print(
        "Streams generate candidates differently, but all streams are ranked by "
        "combined floor/cokernel pressure and Pareto status."
    )
    for length, odd_steps in rows:
        search_row(length=length, odd_steps=odd_steps, args=args, rng=rng)


if __name__ == "__main__":
    main()
