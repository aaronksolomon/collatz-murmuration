"""Cross-domain survey for integer-supplied cycle-row words."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import rho_vector, uniform_ab_parity_vector
from collatz.rho_cascade import max_prefix_excess, normalized_offset
from tools.adversarial_trace_floor import TraceFloorCandidate
from tools.probe_hercher_affine_pressure import record_for_word
from tools.probe_weighted_recovery_profiles import (
    RecoveryProfile,
    ab_profile_context,
    profile_word,
    random_swaps,
)
from tools.tailored_trace_reverse_probe import read_forward_csv


@dataclass(frozen=True)
class SurveyRecord:
    """One word scored across the active research coordinate systems."""

    source: str
    word: tuple[int, ...]
    floor_ratio: float
    return_bits: float | None
    profile: RecoveryProfile
    min_rho_bits: float
    rho_spread_bits: float
    hercher_m: int
    hercher_load: float
    hercher_effective_ratio: float
    green_share: float | None
    black_share: float | None
    white_share: float | None
    address_normalized_offset: float | None
    address_max_prefix_excess: float | None


def int_log2(value: int) -> float:
    """Return a stable approximate log2 for a positive integer."""
    if value <= 0:
        raise ValueError("value must be positive")
    shift = max(0, value.bit_length() - 53)
    return shift + log2(value >> shift)


def rotate(word: tuple[int, ...], root: int) -> tuple[int, ...]:
    """Return cyclic rotation rooted at ``root``."""
    return word[root:] + word[:root]


def dyadic_address_for_rooted_word(word: tuple[int, ...]) -> tuple[int, ...] | None:
    """Return the rho-cascade address for a leading-one rooted word."""
    if not word or word[0] != 1:
        return None
    return tuple(reversed(word[1:]))


def floor_ratio_for_word(word: tuple[int, ...], *, ab_weight: float) -> float:
    """Return AB-relative minimum reciprocal-prefix weight."""
    return minimum_reciprocal_prefix_weight(word) / ab_weight


def rho_shape(word: tuple[int, ...]) -> tuple[float, float]:
    """Return cyclic rho min bits and spread bits."""
    rhos = rho_vector(word)
    minimum = min(rhos)
    spread = max(rhos) - minimum
    return int_log2(minimum), int_log2(spread) if spread else 0.0


def survey_word(
    *,
    source: str,
    word: tuple[int, ...],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    return_bits: float | None = None,
    candidate: TraceFloorCandidate | None = None,
) -> SurveyRecord:
    """Score one word across AB, Hercher, modular, mass, and rho coordinates."""
    profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    hercher = record_for_word(word)
    min_rho_bits, rho_spread_bits = rho_shape(word)
    rooted = rotate(word, profile.minimum_root)
    address = dyadic_address_for_rooted_word(rooted)
    address_offset = None
    address_excess = None
    if address is not None:
        address_offset = float(normalized_offset(address))
        address_excess = max_prefix_excess(address)

    return SurveyRecord(
        source=source,
        word=word,
        floor_ratio=floor_ratio_for_word(word, ab_weight=ab_weight),
        return_bits=return_bits,
        profile=profile,
        min_rho_bits=min_rho_bits,
        rho_spread_bits=rho_spread_bits,
        hercher_m=hercher.local_minima,
        hercher_load=hercher.local_minimum_load,
        hercher_effective_ratio=hercher.forcing_effective_ratio,
        green_share=candidate.modular.green_share if candidate is not None else None,
        black_share=candidate.modular.black_share if candidate is not None else None,
        white_share=candidate.modular.white_share if candidate is not None else None,
        address_normalized_offset=address_offset,
        address_max_prefix_excess=address_excess,
    )


def random_fixed_row_records(
    *,
    row: tuple[int, int],
    ab_word: tuple[int, ...],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    samples: int,
    swap_depth: int,
    rng: random.Random,
) -> tuple[SurveyRecord, ...]:
    """Return random fixed-row records using swaps from the AB word."""
    return tuple(
        survey_word(
            source="random",
            word=word,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
        )
        for word in random_swaps(ab_word, depth=swap_depth, samples=samples, rng=rng)
    )


def quantile(values: list[float], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        raise ValueError("values must not be empty")
    ordered = sorted(values)
    index = round(fraction * (len(ordered) - 1))
    return ordered[index]


def optional(value: float | None, *, digits: int = 3) -> str:
    """Return display text for an optional float."""
    return "-" if value is None else f"{value:.{digits}f}"


def print_cohort_summary(records: tuple[SurveyRecord, ...]) -> None:
    """Print cohort quantiles for the survey records."""
    print("## Cohort Shape")
    print()
    print(
        "| source | count | floor q50/q90/top | loss q50/q90/top | "
        "deficit q50/q90/top | share32 q50/q90/top | rho-min bits q50/top | m q50/top |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|")
    for source in sorted({record.source for record in records}):
        selected = [record for record in records if record.source == source]
        fields = {
            "floor": [record.floor_ratio for record in selected],
            "loss": [record.profile.weighted_loss_bits for record in selected],
            "deficit": [record.profile.ab_deficit_area for record in selected],
            "share32": [record.profile.early_share_32 for record in selected],
            "rho": [record.min_rho_bits for record in selected],
            "m": [float(record.hercher_m) for record in selected],
        }
        print(
            f"| {source} | {len(selected)} | "
            f"{quantile(fields['floor'], 0.5):.3f}/"
            f"{quantile(fields['floor'], 0.9):.3f}/"
            f"{max(fields['floor']):.3f} | "
            f"{quantile(fields['loss'], 0.5):.3f}/"
            f"{quantile(fields['loss'], 0.9):.3f}/"
            f"{max(fields['loss']):.3f} | "
            f"{quantile(fields['deficit'], 0.5):.3f}/"
            f"{quantile(fields['deficit'], 0.9):.3f}/"
            f"{max(fields['deficit']):.3f} | "
            f"{quantile(fields['share32'], 0.5):.3f}/"
            f"{quantile(fields['share32'], 0.9):.3f}/"
            f"{max(fields['share32']):.3f} | "
            f"{quantile(fields['rho'], 0.5):.1f}/{max(fields['rho']):.1f} | "
            f"{quantile(fields['m'], 0.5):.0f}/{max(fields['m']):.0f} |"
        )


def print_top_records(records: tuple[SurveyRecord, ...], *, top: int) -> None:
    """Print top records by AB floor."""
    print()
    print("## Top Floor Records")
    print()
    print(
        "| source | rank | floor | Q | loss | def area | share32 | "
        "rho bits | rho spread | m | load | E/m | color | addr offset | addr excess |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|")
    for rank, record in enumerate(
        sorted(records, key=lambda item: item.floor_ratio, reverse=True)[:top],
        start=1,
    ):
        color = (
            "-"
            if record.green_share is None
            else (
                f"g={record.green_share:.3f} "
                f"b={record.black_share:.3f} "
                f"w={record.white_share:.3f}"
            )
        )
        print(
            f"| {record.source} | {rank} | {record.floor_ratio:.3f} | "
            f"{optional(record.return_bits)} | "
            f"{record.profile.weighted_loss_bits:.3f} | "
            f"{record.profile.ab_deficit_area:.3f} | "
            f"{record.profile.early_share_32:.3f} | "
            f"{record.min_rho_bits:.1f} | {record.rho_spread_bits:.1f} | "
            f"{record.hercher_m} | {record.hercher_load:.3f} | "
            f"{record.hercher_effective_ratio:.3f} | {color} | "
            f"{optional(record.address_normalized_offset)} | "
            f"{optional(record.address_max_prefix_excess)} |"
        )


def run_survey(
    *,
    forward_csv: Path,
    random_samples: int,
    random_swap_depth: int,
    rng: random.Random,
) -> tuple[SurveyRecord, ...]:
    """Return records for supplied words, AB baseline, and random baseline."""
    candidates = read_forward_csv(forward_csv)
    if not candidates:
        raise ValueError("forward CSV contains no candidates")
    rows = sorted({candidate.row for candidate in candidates})
    records: list[SurveyRecord] = []
    for row in rows:
        ab_word = uniform_ab_parity_vector(*row)
        ab_weight, ab_prefixes = ab_profile_context(ab_word)
        records.append(
            survey_word(
                source="AB",
                word=ab_word,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
            )
        )
        records.extend(
            random_fixed_row_records(
                row=row,
                ab_word=ab_word,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
                samples=random_samples,
                swap_depth=random_swap_depth,
                rng=rng,
            )
        )
        records.extend(
            survey_word(
                source="supplied",
                word=candidate.word,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
                return_bits=candidate.return_bits,
                candidate=candidate,
            )
            for candidate in candidates
            if candidate.row == row
        )
    return tuple(records)


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI options."""
    if args.random_samples <= 0:
        raise SystemExit("--random-samples must be positive")
    if args.random_swap_depth <= 0:
        raise SystemExit("--random-swap-depth must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--forward-csv", type=Path, required=True)
    parser.add_argument("--random-samples", type=int, default=500)
    parser.add_argument("--random-swap-depth", type=int, default=32)
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument("--seed", type=int, default=20260606)
    args = parser.parse_args()
    validate_args(args)

    records = run_survey(
        forward_csv=args.forward_csv,
        random_samples=args.random_samples,
        random_swap_depth=args.random_swap_depth,
        rng=random.Random(args.seed),
    )
    print("# Integer-Supply Cross-Domain Survey")
    print()
    print(f"forward_csv: {args.forward_csv}")
    print_cohort_summary(records)
    print_top_records(records, top=args.top)


if __name__ == "__main__":
    main()
