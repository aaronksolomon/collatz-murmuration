"""Probe H4 lower-envelope superposition from exact H2 responses."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import random
import sys
from dataclasses import dataclass
from fractions import Fraction
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import parity_vector_to_int, uniform_ab_parity_vector
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class H2Response:
    """Exact H2 response vector."""

    removed: int
    inserted: int
    response: tuple[Fraction, ...]


@dataclass(frozen=True)
class H4Record:
    """One H4 superposition test record."""

    removed_a: int
    inserted_a: int
    removed_b: int
    inserted_b: int
    word_int: int
    exact_loss_bits: float
    predicted_loss_bits: float
    error_bits: float
    exact_well: int
    predicted_well: int
    response_linf_log2: float


def fraction_log2(value: Fraction) -> float:
    """Return approximate log2 for a positive exact value."""
    if value <= 0:
        return float("-inf")
    return log2(value.numerator) - log2(value.denominator)


def profile_loss_bits(values: tuple[Fraction, ...], ab_floor: Fraction) -> tuple[float, int]:
    """Return multiplicative lower-envelope loss bits and active index."""
    index = min(range(len(values)), key=lambda item: values[item])
    floor = values[index]
    if floor >= ab_floor:
        return 0.0, index
    return fraction_log2(ab_floor) - fraction_log2(floor), index


def h2_response(
    ab_word: tuple[int, ...],
    *,
    removed: int,
    inserted: int,
    reference_profile: tuple[Fraction, ...] | None = None,
) -> H2Response:
    """Return exact H2 response for one legal one-zero swap."""
    if reference_profile is None:
        reference_profile = cyclic_cocycle_profile(ab_word).fixed_points
    bits = list(ab_word)
    bits[removed] = 0
    bits[inserted] = 1
    profile = cyclic_cocycle_profile(tuple(bits)).fixed_points
    return H2Response(
        removed=removed,
        inserted=inserted,
        response=tuple(
            value - reference_value
            for value, reference_value in zip(
                profile,
                reference_profile,
                strict=True,
            )
        ),
    )


def h4_word(
    ab_word: tuple[int, ...],
    *,
    removed_a: int,
    inserted_a: int,
    removed_b: int,
    inserted_b: int,
) -> tuple[int, ...]:
    """Return AB word after two disjoint one-zero swaps."""
    bits = list(ab_word)
    for removed in (removed_a, removed_b):
        bits[removed] = 0
    for inserted in (inserted_a, inserted_b):
        bits[inserted] = 1
    return tuple(bits)


def sampled_h4_records(
    *,
    row: tuple[int, int],
    samples: int,
    seed: int,
    progress_every: int = 0,
    response_cache_limit: int | None = None,
) -> tuple[H4Record, ...]:
    """Sample H4 moves and compare exact vs H2-superposed lower envelope."""
    rng = random.Random(seed)
    ab_word = uniform_ab_parity_vector(*row)
    ab_profile = cyclic_cocycle_profile(ab_word).fixed_points
    ab_floor = min(ab_profile)
    ones = tuple(index for index, bit in enumerate(ab_word) if bit == 1)
    zeros = tuple(index for index, bit in enumerate(ab_word) if bit == 0)
    response_cache: dict[tuple[int, int], H2Response] = {}
    records = []
    for sample_index in range(1, samples + 1):
        removed_a, removed_b = rng.sample(ones, 2)
        inserted_a, inserted_b = rng.sample(zeros, 2)
        first = cached_h2_response(
            response_cache,
            ab_word,
            removed=removed_a,
            inserted=inserted_a,
            reference_profile=ab_profile,
            cache_limit=response_cache_limit,
        )
        second = cached_h2_response(
            response_cache,
            ab_word,
            removed=removed_b,
            inserted=inserted_b,
            reference_profile=ab_profile,
            cache_limit=response_cache_limit,
        )
        word = h4_word(
            ab_word,
            removed_a=removed_a,
            inserted_a=inserted_a,
            removed_b=removed_b,
            inserted_b=inserted_b,
        )
        exact_values = cyclic_cocycle_profile(word).fixed_points
        predicted_values = tuple(
            base + first_delta + second_delta
            for base, first_delta, second_delta in zip(
                ab_profile,
                first.response,
                second.response,
                strict=True,
            )
        )
        exact_loss, exact_well = profile_loss_bits(exact_values, ab_floor)
        predicted_loss, predicted_well = profile_loss_bits(predicted_values, ab_floor)
        residual = tuple(
            exact - predicted
            for exact, predicted in zip(exact_values, predicted_values, strict=True)
        )
        linf = max(abs(value) for value in residual)
        records.append(
            H4Record(
                removed_a=removed_a,
                inserted_a=inserted_a,
                removed_b=removed_b,
                inserted_b=inserted_b,
                word_int=parity_vector_to_int(word),
                exact_loss_bits=exact_loss,
                predicted_loss_bits=predicted_loss,
                error_bits=predicted_loss - exact_loss,
                exact_well=exact_well,
                predicted_well=predicted_well,
                response_linf_log2=fraction_log2(linf) if linf else float("-inf"),
            )
        )
        if progress_every and sample_index % progress_every == 0:
            print(
                f"progress row={row[0]},{row[1]} samples={sample_index}/{samples} "
                f"h2_cache={len(response_cache)}",
                file=sys.stderr,
                flush=True,
            )
    return tuple(records)


def cached_h2_response(
    cache: dict[tuple[int, int], H2Response],
    ab_word: tuple[int, ...],
    *,
    removed: int,
    inserted: int,
    reference_profile: tuple[Fraction, ...],
    cache_limit: int | None,
) -> H2Response:
    """Return an H2 response with optional bounded caching."""
    key = (removed, inserted)
    if cache_limit == 0:
        return h2_response(
            ab_word,
            removed=removed,
            inserted=inserted,
            reference_profile=reference_profile,
        )
    if key in cache:
        return cache[key]
    response = h2_response(
        ab_word,
        removed=removed,
        inserted=inserted,
        reference_profile=reference_profile,
    )
    if cache_limit is None or len(cache) < cache_limit:
        cache[key] = response
    return response


def write_csv(path: Path, records: tuple[H4Record, ...]) -> None:
    """Write H4 records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            (
                "removed_a",
                "inserted_a",
                "removed_b",
                "inserted_b",
                "word_int",
                "exact_loss_bits",
                "predicted_loss_bits",
                "error_bits",
                "exact_well",
                "predicted_well",
                "response_linf_log2",
            )
        )
        for record in records:
            writer.writerow(
                (
                    record.removed_a,
                    record.inserted_a,
                    record.removed_b,
                    record.inserted_b,
                    record.word_int,
                    f"{record.exact_loss_bits:.17g}",
                    f"{record.predicted_loss_bits:.17g}",
                    f"{record.error_bits:.17g}",
                    record.exact_well,
                    record.predicted_well,
                    f"{record.response_linf_log2:.17g}",
                )
            )


def quantile(values: list[float], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        return 0.0
    ordered = sorted(values)
    index = min(len(ordered) - 1, round(fraction * (len(ordered) - 1)))
    return ordered[index]


def print_report(records: tuple[H4Record, ...]) -> None:
    """Print compact H4 report."""
    finite = [
        record
        for record in records
        if record.predicted_loss_bits != float("inf")
        and record.predicted_loss_bits != float("-inf")
    ]
    invalid = len(records) - len(finite)
    abs_errors = [abs(record.error_bits) for record in finite]
    well_matches = sum(record.exact_well == record.predicted_well for record in records)
    print("# AB/Green H4 Superposition Probe")
    print()
    print(f"samples: {len(records)}")
    print(f"invalid/nonpositive predicted envelopes: {invalid}")
    print(f"well match rate: {well_matches / len(records):.3f}")
    if abs_errors:
        print(
            "finite abs error bits q50/q90/max: "
            f"{quantile(abs_errors, 0.5):.6f}/"
            f"{quantile(abs_errors, 0.9):.6f}/"
            f"{max(abs_errors):.6f}"
        )
    print()
    print("| rank | exact | predicted | error | exact well | predicted well |")
    print("|---:|---:|---:|---:|---:|---:|")
    for rank, record in enumerate(
        sorted(records, key=lambda item: abs(item.error_bits), reverse=True)[:12],
        start=1,
    ):
        print(
            f"| {rank} | {record.exact_loss_bits:.6f} | "
            f"{record.predicted_loss_bits:.6f} | {record.error_bits:.6f} | "
            f"{record.exact_well} | {record.predicted_well} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--samples", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=20260615)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument(
        "--response-cache-limit",
        type=int,
        default=None,
        help="maximum H2 response vectors to cache; use 0 to disable caching",
    )
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")
    if args.response_cache_limit is not None and args.response_cache_limit < 0:
        raise SystemExit("--response-cache-limit must be nonnegative")

    records = sampled_h4_records(
        row=args.row,
        samples=args.samples,
        seed=args.seed,
        progress_every=args.progress_every,
        response_cache_limit=args.response_cache_limit,
    )
    print_report(records)
    if args.csv is not None:
        write_csv(args.csv, records)
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
