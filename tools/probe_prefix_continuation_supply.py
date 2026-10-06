"""Test whether lifted prefix cylinders have unusually rich row continuations."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import random
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cycle_denominator
from collatz.maps import accelerated_collatz_step
from tools.profile_parity_cylinders import apply_word, parity_cylinder_residue
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class PrefixSupplyRecord:
    """Continuation supply for one prefix cylinder."""

    prefix: tuple[int, ...]
    source: str
    row: tuple[int, int]
    samples: int
    residual_length: int
    residual_odd_steps: int
    residue: int
    endpoint: int
    matched_suffix: int
    positive_denominator: int
    survival: int

    @property
    def odd_steps(self) -> int:
        """Return prefix odd count."""
        return sum(self.prefix)

    @property
    def match_rate(self) -> float:
        """Return suffix-row match rate."""
        return self.matched_suffix / self.samples if self.samples else 0.0

    @property
    def positive_rate(self) -> float:
        """Return positive-denominator continuation rate."""
        return self.positive_denominator / self.samples if self.samples else 0.0

    @property
    def survival_rate(self) -> float:
        """Return residual-length survival rate."""
        return self.survival / self.samples if self.samples else 0.0


def parse_prefix(text: str) -> tuple[int, ...]:
    """Parse a binary prefix word."""
    if not text or any(character not in {"0", "1"} for character in text):
        raise argparse.ArgumentTypeError("prefix must be a nonempty binary word")
    return tuple(int(character) for character in text)


def word_text(word: tuple[int, ...]) -> str:
    """Return binary word text."""
    return "".join(str(bit) for bit in word)


def random_prefix(length: int, odd_steps: int, rng: random.Random) -> tuple[int, ...]:
    """Return a random fixed-row prefix."""
    positions = set(rng.sample(range(length), odd_steps))
    return tuple(1 if index in positions else 0 for index in range(length))


def sampled_lifts(
    *,
    residue: int,
    modulus: int,
    min_bits: int,
    max_bits: int,
    samples: int,
    rng: random.Random,
) -> tuple[int, ...]:
    """Return sampled positive starts in a parity cylinder and bit window."""
    lower = 1 << (min_bits - 1)
    upper = 1 << max_bits
    first_t = max(0, (lower - residue + modulus - 1) // modulus)
    last_t = (upper - 1 - residue) // modulus
    if last_t < first_t:
        return ()
    count = last_t - first_t + 1
    if samples >= count:
        return tuple(residue + modulus * t for t in range(first_t, last_t + 1))
    return tuple(
        residue + modulus * rng.randint(first_t, last_t)
        for _ in range(samples)
    )


def continuation_word(start: int, length: int) -> tuple[int, ...]:
    """Return a parity word of requested length from start."""
    value = start
    bits = []
    for _ in range(length):
        bits.append(value & 1)
        value = accelerated_collatz_step(value)
    return tuple(bits)


def score_prefix(
    *,
    prefix: tuple[int, ...],
    source: str,
    row: tuple[int, int],
    min_bits: int,
    max_bits: int,
    samples: int,
    rng: random.Random,
) -> PrefixSupplyRecord:
    """Estimate continuation supply for one prefix cylinder."""
    length, odd_steps = row
    residual_length = length - len(prefix)
    residual_odd_steps = odd_steps - sum(prefix)
    if residual_length < 0 or residual_odd_steps < 0 or residual_odd_steps > residual_length:
        raise ValueError("prefix is incompatible with target row")
    residue = parity_cylinder_residue(prefix)
    modulus = 1 << len(prefix)
    starts = sampled_lifts(
        residue=residue,
        modulus=modulus,
        min_bits=min_bits,
        max_bits=max_bits,
        samples=samples,
        rng=rng,
    )
    matched_suffix = 0
    positive_denominator = 0
    survival = 0
    for start in starts:
        endpoint = apply_word(prefix, start)
        suffix = continuation_word(endpoint, residual_length)
        survival += 1
        if sum(suffix) != residual_odd_steps:
            continue
        matched_suffix += 1
        if cycle_denominator((*prefix, *suffix)) > 0:
            positive_denominator += 1
    endpoint_at_residue = apply_word(prefix, residue or modulus)
    return PrefixSupplyRecord(
        prefix=prefix,
        source=source,
        row=row,
        samples=len(starts),
        residual_length=residual_length,
        residual_odd_steps=residual_odd_steps,
        residue=residue,
        endpoint=endpoint_at_residue,
        matched_suffix=matched_suffix,
        positive_denominator=positive_denominator,
        survival=survival,
    )


def matched_random_prefixes(
    prefix: tuple[int, ...],
    *,
    count: int,
    rng: random.Random,
) -> tuple[tuple[int, ...], ...]:
    """Return random prefixes with the same length and odd count."""
    length = len(prefix)
    odd_steps = sum(prefix)
    prefixes = []
    while len(prefixes) < count:
        candidate = random_prefix(length, odd_steps, rng)
        if candidate != prefix:
            prefixes.append(candidate)
    return tuple(prefixes)


def run_probe(
    *,
    row: tuple[int, int],
    prefixes: tuple[tuple[int, ...], ...],
    random_count: int,
    min_bits: int,
    max_bits: int,
    samples: int,
    rng: random.Random,
) -> tuple[PrefixSupplyRecord, ...]:
    """Run continuation supply comparisons."""
    records = []
    for index, prefix in enumerate(prefixes, start=1):
        records.append(
            score_prefix(
                prefix=prefix,
                source=f"target-{index}",
                row=row,
                min_bits=min_bits,
                max_bits=max_bits,
                samples=samples,
                rng=rng,
            )
        )
        for random_index, random_word in enumerate(
            matched_random_prefixes(prefix, count=random_count, rng=rng),
            start=1,
        ):
            records.append(
                score_prefix(
                    prefix=random_word,
                    source=f"target-{index}-random-{random_index}",
                    row=row,
                    min_bits=min_bits,
                    max_bits=max_bits,
                    samples=samples,
                    rng=rng,
                )
            )
    return tuple(records)


def print_report(records: tuple[PrefixSupplyRecord, ...]) -> None:
    """Print continuation supply report."""
    print("# Prefix Continuation Supply Probe")
    print()
    print(
        "| source | prefix | k | v | residue | endpoint | residual row | "
        "samples | suffix matches | positive D | match rate | positive rate |"
    )
    print("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for record in records:
        print(
            f"| {record.source} | `{word_text(record.prefix)}` | {len(record.prefix)} | "
            f"{record.odd_steps} | {record.residue} | {record.endpoint} | "
            f"({record.residual_length},{record.residual_odd_steps}) | "
            f"{record.samples} | {record.matched_suffix} | "
            f"{record.positive_denominator} | {record.match_rate:.5f} | "
            f"{record.positive_rate:.5f} |"
        )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI inputs."""
    if args.random_count < 0:
        raise SystemExit("--random-count must be non-negative")
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.min_bits <= 0 or args.max_bits < args.min_bits:
        raise SystemExit("bit window requires 0 < --min-bits <= --max-bits")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, required=True)
    parser.add_argument("--prefix", action="append", type=parse_prefix, required=True)
    parser.add_argument("--random-count", type=int, default=12)
    parser.add_argument("--min-bits", type=int, default=38)
    parser.add_argument("--max-bits", type=int, default=96)
    parser.add_argument("--samples", type=int, default=5_000)
    parser.add_argument("--seed", type=int, default=20260605)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    validate_args(args)

    records = run_probe(
        row=args.row,
        prefixes=tuple(args.prefix),
        random_count=args.random_count,
        min_bits=args.min_bits,
        max_bits=args.max_bits,
        samples=args.samples,
        rng=random.Random(args.seed),
    )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(records)
        print(f"wrote report: {args.output}")
    else:
        print_report(records)


if __name__ == "__main__":
    main()
