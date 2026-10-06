"""Probe Haar-root and low-loss tails inside fixed two-sided cylinders."""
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

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_cylinder_residue_supply import _BITS, bits
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word, rotate
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class CylinderSpec:
    """A rooted two-sided cylinder to condition on."""

    label: str
    row: tuple[int, int]
    incoming: tuple[int, ...]
    outgoing: tuple[int, ...]


@dataclass(frozen=True)
class ExtensionStats:
    """Tail rates for random symbolic completions of one rooted cylinder."""

    spec: CylinderSpec
    samples: int
    root_min_rate: float
    canonical_cylinder_rate: float
    loss2_rate: float
    loss25_rate: float
    loss3_rate: float
    floor15_rate: float
    root_min_loss3_rate: float
    root_min_floor15_rate: float


def named_h6_specs() -> tuple[CylinderSpec, ...]:
    """Return named high-lift H6 cylinders from the current reports."""
    return (
        CylinderSpec("317/184 loss<=3.5 top", (317, 184), _BITS("001000"), _BITS("1110011000")),
        CylinderSpec("317/184 all top", (317, 184), _BITS("110000"), _BITS("1111000001")),
        CylinderSpec("317/184 loss<=3 top", (317, 184), _BITS("010000"), _BITS("1101011111")),
        CylinderSpec("317/184 floor>=0.15 top", (317, 184), _BITS("011000"), _BITS("1111010101")),
        CylinderSpec("317/190 loss<=3 top", (317, 190), _BITS("100000"), _BITS("1100101010")),
        CylinderSpec("317/190 all top", (317, 190), _BITS("101000"), _BITS("1011100001")),
        CylinderSpec("317/190 loss<=3 2nd", (317, 190), _BITS("011000"), _BITS("1111000101")),
    )


def random_bits_fixed_ones(length: int, ones: int, rng: random.Random) -> tuple[int, ...]:
    """Return a random bit tuple of fixed length and one count."""
    if not 0 <= ones <= length:
        raise ValueError("ones must be between 0 and length")
    positions = set(rng.sample(range(length), ones))
    return tuple(1 if index in positions else 0 for index in range(length))


def random_matched_spec(
    spec: CylinderSpec,
    *,
    rng: random.Random,
    label: str,
) -> CylinderSpec:
    """Return a random cylinder with the same incoming/outgoing one counts."""
    return CylinderSpec(
        label=label,
        row=spec.row,
        incoming=random_bits_fixed_ones(len(spec.incoming), sum(spec.incoming), rng),
        outgoing=random_bits_fixed_ones(len(spec.outgoing), sum(spec.outgoing), rng),
    )


def random_completion(spec: CylinderSpec, *, rng: random.Random) -> tuple[int, ...]:
    """Return a random fixed-row word with `outgoing + middle + incoming`."""
    length, odd_steps = spec.row
    fixed_ones = sum(spec.incoming) + sum(spec.outgoing)
    middle_length = length - len(spec.incoming) - len(spec.outgoing)
    middle_ones = odd_steps - fixed_ones
    if middle_length < 0:
        raise ValueError("cylinder is longer than row")
    middle = random_bits_fixed_ones(middle_length, middle_ones, rng)
    return spec.outgoing + middle + spec.incoming


def score_spec(
    spec: CylinderSpec,
    *,
    samples: int,
    rng: random.Random,
) -> ExtensionStats:
    """Sample completions and score root placement plus low-loss tails."""
    ab_word = uniform_ab_parity_vector(*spec.row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    root_min = 0
    canonical_cylinder = 0
    loss2 = 0
    loss25 = 0
    loss3 = 0
    floor15 = 0
    root_min_loss3 = 0
    root_min_floor15 = 0
    for _ in range(samples):
        word = random_completion(spec, rng=rng)
        profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
        rooted = rotate(word, profile.minimum_root)
        is_root_min = profile.minimum_root == 0
        floor_ratio = minimum_reciprocal_prefix_weight(word) / ab_weight
        if is_root_min:
            root_min += 1
        if rooted[: len(spec.outgoing)] == spec.outgoing and rooted[-len(spec.incoming) :] == (
            spec.incoming
        ):
            canonical_cylinder += 1
        if profile.weighted_loss_bits <= 2.0:
            loss2 += 1
        if profile.weighted_loss_bits <= 2.5:
            loss25 += 1
        if profile.weighted_loss_bits <= 3.0:
            loss3 += 1
            if is_root_min:
                root_min_loss3 += 1
        if floor_ratio >= 0.15:
            floor15 += 1
            if is_root_min:
                root_min_floor15 += 1
    return ExtensionStats(
        spec=spec,
        samples=samples,
        root_min_rate=root_min / samples,
        canonical_cylinder_rate=canonical_cylinder / samples,
        loss2_rate=loss2 / samples,
        loss25_rate=loss25 / samples,
        loss3_rate=loss3 / samples,
        floor15_rate=floor15 / samples,
        root_min_loss3_rate=root_min_loss3 / samples,
        root_min_floor15_rate=root_min_floor15 / samples,
    )


def print_report(stats: tuple[ExtensionStats, ...]) -> None:
    """Print a markdown extension-tail report."""
    print("# Cylinder Extension Tail Probe")
    print()
    print(
        "| label | row | incoming | outgoing | root=min | canonical | "
        "loss<=2 | loss<=2.5 | loss<=3 | floor>=0.15 | root&loss<=3 | root&floor>=0.15 |"
    )
    print("|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for stat in stats:
        spec = stat.spec
        print(
            f"| {spec.label} | {spec.row} | `{bits(spec.incoming)}` | `{bits(spec.outgoing)}` | "
            f"{stat.root_min_rate:.4f} | {stat.canonical_cylinder_rate:.4f} | "
            f"{stat.loss2_rate:.4f} | {stat.loss25_rate:.4f} | {stat.loss3_rate:.4f} | "
            f"{stat.floor15_rate:.4f} | {stat.root_min_loss3_rate:.4f} | "
            f"{stat.root_min_floor15_rate:.4f} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row)
    parser.add_argument("--samples", type=int, default=2000)
    parser.add_argument("--matched-controls", type=int, default=3)
    parser.add_argument("--seed", type=int, default=20260605)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.matched_controls < 0:
        raise SystemExit("--matched-controls must be non-negative")

    rng = random.Random(args.seed)
    specs = [spec for spec in named_h6_specs() if args.row is None or spec.row == args.row]
    expanded: list[CylinderSpec] = []
    for spec in specs:
        expanded.append(spec)
        for index in range(args.matched_controls):
            expanded.append(
                random_matched_spec(
                    spec,
                    rng=rng,
                    label=f"{spec.label} matched-control-{index + 1}",
                )
            )

    stats = tuple(score_spec(spec, samples=args.samples, rng=rng) for spec in expanded)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(stats)
        print(f"wrote report: {args.output}")
    else:
        print_report(stats)


if __name__ == "__main__":
    main()
