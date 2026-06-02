"""Probe low-q fiber divisibility across generalized mx+q cycle words."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from math import gcd, log2, sqrt
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import (
    boundary_run_pairs,
    cycle_denominator,
    cyclic_numerator,
    min_rho,
    uniform_ab_parity_vector,
)
from tools.probe_floor_cokernel import exact_necklaces, parse_row, sampled_fixed_row_words
from tools.probe_rho_bridge_frontier import block_term_shares


@dataclass(frozen=True)
class FiberRecord:
    """One word with generalized fiber divisibility and structure metrics."""

    word: tuple[int, ...]
    multiplier: int
    denominator: int
    rho: int
    q0: int
    absorbed_bits: float
    min_rho_ratio: float
    eff_ratio: float
    local_minima: int
    max_one_run: int
    max_zero_run: int


def max_run(word: tuple[int, ...], bit: int) -> int:
    """Return max cyclic run length for one bit."""
    best = 0
    current = 0
    for value in word + word:
        if value == bit:
            current += 1
            best = max(best, min(current, len(word)))
        else:
            current = 0
    return best


def effective_ratio(word: tuple[int, ...], *, multiplier: int) -> float:
    """Return normalized inverse-Simpson Hercher term count."""
    shares = (
        block_term_shares(word)
        if multiplier == 3
        else generalized_term_shares(word, multiplier)
    )
    if not shares:
        return 0.0
    return 1 / sum(share * share for share in shares) / len(shares)


def generalized_term_shares(word: tuple[int, ...], multiplier: int) -> tuple[float, ...]:
    """Return sorted odd-step numerator contribution shares for general multiplier."""
    terms = []
    denominator = 1
    remaining = sum(word)
    for bit in word:
        if bit:
            remaining -= 1
            terms.append(denominator * multiplier**remaining)
        denominator *= 2
    total = sum(terms)
    if total == 0:
        return ()
    return tuple(sorted((term / total for term in terms), reverse=True))


def record_for_word(
    word: tuple[int, ...],
    *,
    multiplier: int,
    denominator: int,
    ab_min_rho: int,
) -> FiberRecord:
    """Build one generalized fiber record."""
    rho = cyclic_numerator(word, multiplier=multiplier)
    absorbed = gcd(abs(denominator), rho)
    q0 = abs(denominator) // absorbed
    pairs = boundary_run_pairs(word)
    return FiberRecord(
        word=word,
        multiplier=multiplier,
        denominator=denominator,
        rho=rho,
        q0=q0,
        absorbed_bits=log2(absorbed),
        min_rho_ratio=min_rho(word, multiplier=multiplier) / ab_min_rho,
        eff_ratio=effective_ratio(word, multiplier=multiplier),
        local_minima=len(pairs),
        max_one_run=max_run(word, 1),
        max_zero_run=max_run(word, 0),
    )


def range_text(values: Iterable[float], *, digits: int = 3) -> str:
    """Return min/median/max text."""
    ordered = sorted(values)
    if not ordered:
        return "-"
    return f"{ordered[0]:.{digits}f}/{median(ordered):.{digits}f}/{ordered[-1]:.{digits}f}"


def pearson(left: list[float], right: list[float]) -> float:
    """Return Pearson correlation."""
    if len(left) != len(right) or len(left) < 2:
        return 0.0
    left_mean = sum(left) / len(left)
    right_mean = sum(right) / len(right)
    numerator = sum(
        (left_value - left_mean) * (right_value - right_mean)
        for left_value, right_value in zip(left, right, strict=True)
    )
    left_norm = sqrt(sum((value - left_mean) ** 2 for value in left))
    right_norm = sqrt(sum((value - right_mean) ** 2 for value in right))
    return numerator / left_norm / right_norm if left_norm and right_norm else 0.0


def ranks(values: list[float]) -> list[float]:
    """Return average ranks for values."""
    ordered = sorted((value, index) for index, value in enumerate(values))
    result = [0.0] * len(values)
    cursor = 0
    while cursor < len(ordered):
        end = cursor + 1
        while end < len(ordered) and ordered[end][0] == ordered[cursor][0]:
            end += 1
        rank = (cursor + end - 1) / 2
        for _value, index in ordered[cursor:end]:
            result[index] = rank
        cursor = end
    return result


def spearman(left: list[float], right: list[float]) -> float:
    """Return Spearman rank correlation."""
    return pearson(ranks(left), ranks(right))


def summarize_records(
    *,
    row: tuple[int, int],
    multiplier: int,
    source: str,
    records: list[FiberRecord],
    top: int,
) -> None:
    """Print generalized fiber divisibility summary."""
    denominator = records[0].denominator if records else 0
    print(f"## m={multiplier}, row={row}, D={denominator}, source={source}")
    print()
    print(f"records: {len(records)}")
    print(
        "ranges: "
        f"log2(q0)={range_text((log2(record.q0) for record in records), digits=2)}, "
        f"absorbed_bits={range_text((record.absorbed_bits for record in records), digits=2)}, "
        f"R={range_text((record.min_rho_ratio for record in records))}, "
        f"E/m={range_text((record.eff_ratio for record in records))}"
    )
    print()
    print("### Correlations With Absorbed Bits")
    print()
    print("| feature | pearson | spearman |")
    print("|---|---:|---:|")
    absorbed = [record.absorbed_bits for record in records]
    features = {
        "R": [record.min_rho_ratio for record in records],
        "E/m": [record.eff_ratio for record in records],
        "m": [float(record.local_minima) for record in records],
        "max_one_run": [float(record.max_one_run) for record in records],
        "max_zero_run": [float(record.max_zero_run) for record in records],
    }
    for label, values in features.items():
        print(f"| `{label}` | {pearson(absorbed, values):.3f} | {spearman(absorbed, values):.3f} |")

    print()
    print("### Lowest q0 Words")
    print()
    print("| rank | q0 | log2 q0 | absorbed bits | R | E/m | m | max runs | word |")
    print("|---:|---:|---:|---:|---:|---:|---:|---|---|")
    ordered_records = sorted(
        records,
        key=lambda item: (item.q0, -item.min_rho_ratio),
    )
    for index, record in enumerate(ordered_records[:top], start=1):
        word_text = "".join(str(bit) for bit in record.word)
        if len(word_text) > 96:
            word_text = word_text[:96] + "..."
        print(
            f"| {index} | {record.q0} | {log2(record.q0):.2f} | "
            f"{record.absorbed_bits:.2f} | {record.min_rho_ratio:.3f} | "
            f"{record.eff_ratio:.3f} | {record.local_minima} | "
            f"{record.max_one_run}/{record.max_zero_run} | `{word_text}` |"
        )
    print()


def build_records(
    *,
    row: tuple[int, int],
    multiplier: int,
    samples: int,
    seed: int,
) -> tuple[str, list[FiberRecord]]:
    """Return source label and records."""
    length, odd_steps = row
    rng = random.Random(seed)
    if samples:
        source = f"sampled {samples} seed={seed}"
        words = sampled_fixed_row_words(length, odd_steps, samples=samples, rng=rng)
    else:
        source = "exact necklaces"
        words = exact_necklaces(length, odd_steps, primitive_only=False)
    denominator = cycle_denominator(
        (1,) * odd_steps + (0,) * (length - odd_steps),
        multiplier=multiplier,
    )
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_min_rho = min_rho(ab_word, multiplier=multiplier)
    records = [
        record_for_word(
            word,
            multiplier=multiplier,
            denominator=denominator,
            ab_min_rho=ab_min_rho,
        )
        for word in words
    ]
    return source, records


def main() -> None:
    """Run generalized fiber divisibility probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--multiplier", action="append", type=int)
    parser.add_argument("--samples", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260601)
    parser.add_argument("--top", type=int, default=8)
    args = parser.parse_args()

    rows = args.row or [(8, 5), (10, 6), (11, 7)]
    multipliers = args.multiplier or [3, 5, 7]
    if args.samples < 0:
        raise SystemExit("--samples must be non-negative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if any(multiplier <= 1 or multiplier % 2 == 0 for multiplier in multipliers):
        raise SystemExit("--multiplier values must be odd integers greater than 1")

    print("# Generalized Fiber Divisibility Probe")
    print()
    for row in rows:
        for multiplier in multipliers:
            source, records = build_records(
                row=row,
                multiplier=multiplier,
                samples=args.samples,
                seed=args.seed,
            )
            summarize_records(
                row=row,
                multiplier=multiplier,
                source=source,
                records=records,
                top=args.top,
            )


if __name__ == "__main__":
    main()
