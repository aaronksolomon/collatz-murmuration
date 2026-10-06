"""Probe recurrence structure for accelerated Collatz on Q_odd."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from math import gcd

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import affine_for_parity_vector
from tools.profile_pareto_neighborhoods import parse_word
from tools.profile_parity_cylinders import parity_cylinder_residue


@dataclass(frozen=True)
class QOddCylinderProfile:
    """Nearest fixed-point carry-back profile for one denominator and word."""

    word: tuple[int, ...]
    denominator: int
    residue: int
    modulus: int
    fixed_numerator: Fraction
    best_start: int
    best_end: int
    endpoint_gap: int
    relative_gap: Fraction
    fixed_gap_to_cylinder: Fraction
    congruence_gap_mod_denominator: int


@dataclass(frozen=True)
class ExcursionSummary:
    """One finite fixed-denominator numerator excursion summary."""

    denominator: int
    start: int
    status: str
    steps: int
    max_value: int
    max_ratio: Fraction
    end: int


@dataclass(frozen=True)
class PrefixSummary:
    """Best prefix-level near-return diagnostic along one q-fiber orbit."""

    denominator: int
    start: int
    prefix_length: int
    odd_steps: int
    word: tuple[int, ...]
    value: int
    max_value: int
    drift: Fraction
    injection: Fraction
    relative_displacement: Fraction
    cylinder_fixed_gap: Fraction | None


def qodd_step(value: Fraction) -> Fraction:
    """Return one reduced accelerated Collatz step on rationals."""
    numerator = value.numerator
    denominator = value.denominator
    if numerator % 2 == 0:
        return Fraction(numerator, 2 * denominator)
    return Fraction(3 * numerator + denominator, 2 * denominator)


def fixed_denominator_step(numerator: int, denominator: int) -> int:
    """Return one numerator step for a stable odd denominator.

    This formula is denominator-preserving when ``gcd(denominator, 6) == 1``
    and ``gcd(numerator, denominator) == 1``.
    """
    if denominator <= 0 or denominator % 2 == 0:
        raise ValueError("denominator must be positive and odd")
    if numerator % 2 == 0:
        return numerator // 2
    return (3 * numerator + denominator) // 2


def prime_to_three_part(denominator: int) -> int:
    """Return denominator after removing all factors of 3."""
    if denominator <= 0 or denominator % 2 == 0:
        raise ValueError("denominator must be positive and odd")
    while denominator % 3 == 0:
        denominator //= 3
    return denominator


def q_cylinder_residue(word: tuple[int, ...], denominator: int) -> int:
    """Return numerator residue modulo ``2^n`` realizing ``word`` over ``q``."""
    bits = tuple(int(bit) for bit in word)
    modulus = 1 << len(bits)
    return (denominator * parity_cylinder_residue(bits)) % modulus


def apply_word_to_numerator(word: tuple[int, ...], numerator: int, denominator: int) -> int:
    """Apply a parity word to a fixed-denominator numerator."""
    value = numerator
    for bit in word:
        if value % 2 != bit:
            raise ValueError("numerator does not realize parity word")
        value = fixed_denominator_step(value, denominator)
    return value


def numerator_affine_value(word: tuple[int, ...], numerator: int, denominator: int) -> Fraction:
    """Return the word affine image of one numerator."""
    affine = affine_for_parity_vector(word)
    numerator_image = affine.coefficient * numerator + denominator * affine.offset
    return Fraction(numerator_image, affine.denominator)


def nearest_q_cylinder_starts(
    *,
    residue: int,
    modulus: int,
    denominator: int,
    target: Fraction,
    radius: int,
) -> tuple[int, ...]:
    """Return positive coprime numerator starts in a parity cylinder near target."""
    center = (target - residue) / modulus
    center_floor = center.numerator // center.denominator
    candidates = []
    for lift_index in range(center_floor - radius, center_floor + radius + 2):
        value = residue + lift_index * modulus
        if value > 0 and gcd(value, denominator) == 1:
            candidates.append(value)
    if residue > 0 and gcd(residue, denominator) == 1:
        candidates.append(residue)
    return tuple(sorted(set(candidates), key=lambda value: (abs(Fraction(value) - target), value)))


def profile_q_cylinder(
    word: tuple[int, ...],
    *,
    denominator: int,
    radius: int = 8,
) -> QOddCylinderProfile:
    """Profile nearest fixed-denominator numerator realizing a parity word."""
    if gcd(denominator, 6) != 1:
        raise ValueError("denominator should be stable, so gcd(denominator, 6) must be 1")
    affine = affine_for_parity_vector(word)
    if affine.fixed_point_denominator <= 0:
        raise ValueError("word must have positive fixed-point denominator")
    modulus = affine.denominator
    residue = q_cylinder_residue(word, denominator)
    fixed_numerator = Fraction(denominator * affine.offset, affine.fixed_point_denominator)
    starts = nearest_q_cylinder_starts(
        residue=residue,
        modulus=modulus,
        denominator=denominator,
        target=fixed_numerator,
        radius=radius,
    )
    if not starts:
        raise ValueError("no positive coprime cylinder starts found")
    best_start = starts[0]
    best_end = apply_word_to_numerator(word, best_start, denominator)
    endpoint_gap = abs(best_end - best_start)
    congruence_gap = min(
        (endpoint_gap % denominator),
        (-endpoint_gap % denominator),
    )
    return QOddCylinderProfile(
        word=word,
        denominator=denominator,
        residue=residue,
        modulus=modulus,
        fixed_numerator=fixed_numerator,
        best_start=best_start,
        best_end=best_end,
        endpoint_gap=endpoint_gap,
        relative_gap=Fraction(endpoint_gap, min(best_start, best_end)),
        fixed_gap_to_cylinder=abs(Fraction(best_start) - fixed_numerator),
        congruence_gap_mod_denominator=congruence_gap,
    )


def excursion_summary(
    *,
    start: int,
    denominator: int,
    max_steps: int,
) -> ExcursionSummary:
    """Return drop/cycle/open summary for one fixed-denominator numerator."""
    if gcd(denominator, 6) != 1:
        raise ValueError("denominator should be stable, so gcd(denominator, 6) must be 1")
    if gcd(start, denominator) != 1:
        raise ValueError("start numerator must be coprime to denominator")

    value = start
    max_value = start
    seen = {value: 0}
    for step in range(1, max_steps + 1):
        value = fixed_denominator_step(value, denominator)
        max_value = max(max_value, value)
        if value < start:
            return ExcursionSummary(
                denominator=denominator,
                start=start,
                status="drop",
                steps=step,
                max_value=max_value,
                max_ratio=Fraction(max_value, start),
                end=value,
            )
        if value in seen:
            return ExcursionSummary(
                denominator=denominator,
                start=start,
                status="cycle",
                steps=step - seen[value],
                max_value=max_value,
                max_ratio=Fraction(max_value, start),
                end=value,
            )
        seen[value] = step
    return ExcursionSummary(
        denominator=denominator,
        start=start,
        status="open",
        steps=max_steps,
        max_value=max_value,
        max_ratio=Fraction(max_value, start),
        end=value,
    )


def prefix_summaries(
    *,
    start: int,
    denominator: int,
    max_steps: int,
) -> tuple[PrefixSummary, ...]:
    """Return prefix diagnostics along one fixed-denominator orbit."""
    value = start
    max_value = start
    word: list[int] = []
    summaries = []
    for prefix_length in range(1, max_steps + 1):
        bit = value & 1
        word.append(bit)
        value = fixed_denominator_step(value, denominator)
        max_value = max(max_value, value)
        bits = tuple(word)
        affine = affine_for_parity_vector(bits)
        drift = Fraction(affine.coefficient, affine.denominator)
        injection = Fraction(denominator * affine.offset, affine.denominator)
        displacement = Fraction(abs(value - start), min(value, start))
        fixed_gap = None
        if affine.fixed_point_denominator > 0 and gcd(denominator, 6) == 1:
            try:
                fixed_gap = profile_q_cylinder(
                    bits,
                    denominator=denominator,
                    radius=4,
                ).fixed_gap_to_cylinder
            except ValueError:
                fixed_gap = None
        summaries.append(
            PrefixSummary(
                denominator=denominator,
                start=start,
                prefix_length=prefix_length,
                odd_steps=sum(bits),
                word=bits,
                value=value,
                max_value=max_value,
                drift=drift,
                injection=injection,
                relative_displacement=displacement,
                cylinder_fixed_gap=fixed_gap,
            )
        )
    return tuple(summaries)


def denominator_trace(numerator: int, denominator: int, *, steps: int) -> tuple[int, ...]:
    """Return reduced denominators for a Q_odd trajectory."""
    value = Fraction(numerator, denominator)
    trace = []
    for _ in range(steps):
        trace.append(value.denominator)
        value = qodd_step(value)
    return tuple(trace)


def print_denominator_demo(args: argparse.Namespace) -> None:
    """Print denominator traces for requested starts."""
    print("# Q_odd Denominator Traces")
    print()
    print("| numerator | denominator | prime-to-3 part | trace |")
    print("|---:|---:|---:|---|")
    for denominator in args.denominator:
        for numerator in args.start:
            if gcd(numerator, denominator) != 1:
                continue
            trace = denominator_trace(numerator, denominator, steps=args.steps)
            trace_text = ", ".join(str(value) for value in trace)
            print(
                f"| {numerator} | {denominator} | {prime_to_three_part(denominator)} | "
                f"`{trace_text}` |"
            )


def print_excursion_scan(args: argparse.Namespace) -> None:
    """Print best excursions over small denominators and starts."""
    summaries = []
    for denominator in args.denominator:
        if gcd(denominator, 6) != 1:
            continue
        for start in range(1, args.start_limit + 1, 2):
            if gcd(start, denominator) != 1:
                continue
            summaries.append(
                excursion_summary(
                    start=start,
                    denominator=denominator,
                    max_steps=args.steps,
                )
            )
    summaries.sort(key=lambda item: (float(item.max_ratio), item.steps), reverse=True)
    print("# Fixed-Denominator Excursion Scan")
    print()
    print("| q | start | status | steps | max/start | max | end |")
    print("|---:|---:|---|---:|---:|---:|---:|")
    for summary in summaries[: args.top]:
        print(
            f"| {summary.denominator} | {summary.start} | {summary.status} | "
            f"{summary.steps} | {float(summary.max_ratio):.6g} | "
            f"{summary.max_value} | {summary.end} |"
        )


def print_cylinder_profile(args: argparse.Namespace) -> None:
    """Print q-cylinder profiles for requested words and denominators."""
    print("# Q_odd Parity-Cylinder Profiles")
    print()
    print(
        "| word | q | residue mod 2^n | fixed numerator | best start | best end | "
        "endpoint gap | relative gap | fixed gap | gap mod q distance |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for word_text in args.word:
        word = parse_word(word_text)
        for denominator in args.denominator:
            profile = profile_q_cylinder(word, denominator=denominator, radius=args.radius)
            print(
                f"| `{word_text}` | {denominator} | {profile.residue} | "
                f"{float(profile.fixed_numerator):.6g} | {profile.best_start} | "
                f"{profile.best_end} | {profile.endpoint_gap} | "
                f"{float(profile.relative_gap):.6g} | "
                f"{float(profile.fixed_gap_to_cylinder):.6g} | "
                f"{profile.congruence_gap_mod_denominator} |"
            )


def print_prefix_scan(args: argparse.Namespace) -> None:
    """Print best prefix near-returns for q-fiber orbits."""
    summaries = []
    for denominator in args.denominator:
        if gcd(denominator, 6) != 1:
            continue
        for start in range(1, args.start_limit + 1, 2):
            if gcd(start, denominator) != 1:
                continue
            summaries.extend(
                prefix_summaries(
                    start=start,
                    denominator=denominator,
                    max_steps=args.steps,
                )
            )
    summaries.sort(
        key=lambda item: (
            float(item.relative_displacement),
            -item.prefix_length,
            item.max_value / item.start,
        )
    )
    print("# Q_odd Prefix Near-Return Scan")
    print()
    print(
        "| q | start | n | u | end | max/start | drift | injection | "
        "rel displacement | fixed gap | word |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for summary in summaries[: args.top]:
        word = "".join(str(bit) for bit in summary.word)
        if len(word) > 48:
            word = word[:48] + "..."
        fixed_gap = (
            "-"
            if summary.cylinder_fixed_gap is None
            else f"{float(summary.cylinder_fixed_gap):.6g}"
        )
        print(
            f"| {summary.denominator} | {summary.start} | {summary.prefix_length} | "
            f"{summary.odd_steps} | {summary.value} | "
            f"{summary.max_value / summary.start:.6g} | "
            f"{float(summary.drift):.6g} | {float(summary.injection):.6g} | "
            f"{float(summary.relative_displacement):.6g} | {fixed_gap} | "
            f"`{word}` |"
        )


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "mode",
        choices=("denominators", "excursions", "cylinders", "prefixes"),
    )
    parser.add_argument("--denominator", action="append", type=int)
    parser.add_argument("--start", action="append", type=int)
    parser.add_argument("--start-limit", type=int, default=5000)
    parser.add_argument("--steps", type=int, default=200)
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--word", action="append", default=[])
    parser.add_argument("--radius", type=int, default=8)
    args = parser.parse_args()
    if args.denominator is None:
        args.denominator = [1, 5, 7, 9, 15, 25, 35, 45, 71]
    if args.start is None:
        args.start = [1, 5, 7]
    if args.mode == "cylinders" and not args.word:
        args.word = ["110101101011010", "111001101011010", "110110110110011010"]
    return args


def main() -> None:
    """Run a Q_odd recurrence probe."""
    args = parse_args()
    if args.mode == "denominators":
        print_denominator_demo(args)
    elif args.mode == "excursions":
        print_excursion_scan(args)
    elif args.mode == "cylinders":
        print_cylinder_profile(args)
    elif args.mode == "prefixes":
        print_prefix_scan(args)


if __name__ == "__main__":
    main()
