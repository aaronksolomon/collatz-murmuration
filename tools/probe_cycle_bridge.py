"""Probe fixed-row arbitrary-word loss and defect relative to the AB necklace."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import random
import shlex
import sys
import time
from dataclasses import asdict, dataclass
from fractions import Fraction
from math import log2
from pathlib import Path
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import CocycleProfile, cyclic_cocycle_profile
from collatz.cycles import (
    canonical_parity_vector,
    cyclic_rotations,
    rho_vector,
    uniform_ab_parity_vector,
)
from tools.probe_floor_cokernel import exact_necklaces, parse_row
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.probe_weighted_survivor_classes import run_defect_masses

DEFAULT_OUTPUT_PREFIX = Path("working_data/cycle_bridge/cycle_bridge_probe_20260708")
DEFAULT_ROWS = ((8, 5), (12, 7), (16, 10), (20, 12), (24, 15))
LOG2_3 = log2(3)


@dataclass(frozen=True)
class AlignmentChoice:
    """One metric-minimizing rotation of the AB necklace."""

    value: Fraction | int
    rotation: int


@dataclass(frozen=True)
class BridgeRecord:
    """Exact and diagnostic bridge data for one fixed-row necklace."""

    n: int
    u: int
    source: str
    word: str
    ab_word: str
    m_w: str
    m_A: str
    floor_loss: str
    normalized_floor_loss: str
    normalized_floor_loss_float: float
    ga_minus: str
    ga_minus_float: float
    n_ga_minus: str
    n_ga_minus_float: float
    ga_rotation: int
    hamming_distance: int
    exchange_distance: int
    hamming_rotation: int
    cyclic_interval_discrepancy: int
    discrepancy_rotation: int
    weighted_loss_bits: float
    zero_run_defect_mass: int
    long_one_run_defect_mass: int
    green_min: str
    green_argmin: int
    green_exact_match: int
    mismatch_01_count: int
    mismatch_10_count: int


def fraction_text(value: Fraction) -> str:
    """Return a stable exact fraction string."""
    return f"{value.numerator}/{value.denominator}"


def fraction_float(value: Fraction) -> float:
    """Return a bounded diagnostic float for a nonnegative fraction."""
    if value < 0:
        return -fraction_float(-value)
    if value == 0:
        return 0.0
    return 2.0 ** (log2(value.numerator) - log2(value.denominator))


def rotate(word: tuple[int, ...], shift: int) -> tuple[int, ...]:
    """Return the left rotation rooted at ``shift``."""
    return word[shift:] + word[:shift]


def cyclic_interval_discrepancy(
    word: tuple[int, ...],
    reference: tuple[int, ...],
) -> int:
    """Return maximum absolute signed count over cyclic intervals."""
    if len(word) != len(reference) or sum(word) != sum(reference):
        raise ValueError("cyclic discrepancy requires same-row words")
    prefix = 0
    low = 0
    high = 0
    for bit, reference_bit in zip(word, reference, strict=True):
        prefix += bit - reference_bit
        low = min(low, prefix)
        high = max(high, prefix)
    return high - low


def centered_ga_minus(
    profile: CocycleProfile,
    ab_profile: CocycleProfile,
) -> Fraction:
    """Return the exact centered negative AB-envelope defect."""
    floor_w = profile.floor_coordinate
    floor_ab = ab_profile.floor_coordinate
    defect = max(
        Fraction(0),
        *(
            (ab_value - floor_ab) - (value - floor_w)
            for value, ab_value in zip(
                profile.fixed_points,
                ab_profile.fixed_points,
                strict=True,
            )
        ),
    )
    return defect / floor_ab


def alignment_choices(
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
) -> tuple[AlignmentChoice, AlignmentChoice, AlignmentChoice]:
    """Return metric-specific AB rotations for GA, Hamming, and discrepancy."""
    if len(word) != len(ab_word) or sum(word) != sum(ab_word):
        raise ValueError("alignment requires same-row words")
    candidate_rho = rho_vector(word)
    ab_rho = rho_vector(ab_word)
    candidate_floor = min(candidate_rho)
    ab_floor = min(ab_rho)
    ga_candidates: list[tuple[Fraction, int]] = []
    hamming_candidates: list[tuple[int, int]] = []
    discrepancy_candidates: list[tuple[int, int]] = []
    for shift, ab_rotation in enumerate(cyclic_rotations(ab_word)):
        aligned_ab_rho = rotate(ab_rho, shift)
        defect_numerator = max(
            0,
            *(
                (reference - ab_floor) - (value - candidate_floor)
                for value, reference in zip(
                    candidate_rho,
                    aligned_ab_rho,
                    strict=True,
                )
            ),
        )
        ga_candidates.append((Fraction(defect_numerator, ab_floor), shift))
        hamming_candidates.append(
            (
                sum(bit != reference_bit for bit, reference_bit in zip(word, ab_rotation, strict=True)),
                shift,
            )
        )
        discrepancy_candidates.append((cyclic_interval_discrepancy(word, ab_rotation), shift))
    ga_value, ga_rotation = min(ga_candidates)
    hamming_value, hamming_rotation = min(hamming_candidates)
    discrepancy_value, discrepancy_rotation = min(discrepancy_candidates)
    return (
        AlignmentChoice(ga_value, ga_rotation),
        AlignmentChoice(hamming_value, hamming_rotation),
        AlignmentChoice(discrepancy_value, discrepancy_rotation),
    )


def green_reconstruct(
    word: tuple[int, ...],
    aligned_ab_word: tuple[int, ...],
    *,
    ab_profile: CocycleProfile | None = None,
) -> tuple[Fraction, ...]:
    """Reconstruct ``X_w-X_A`` from the exact candidate-homogeneous recurrence."""
    if len(word) != len(aligned_ab_word) or sum(word) != sum(aligned_ab_word):
        raise ValueError("Green reconstruction requires same-row words")
    reference_profile = ab_profile or cyclic_cocycle_profile(aligned_ab_word)
    coefficients = tuple(Fraction(1 + 2 * bit, 2) for bit in word)
    forcing = tuple(
        Fraction(bit - reference_bit) * (value + Fraction(1, 2))
        for bit, reference_bit, value in zip(
            word,
            aligned_ab_word,
            reference_profile.fixed_points,
            strict=True,
        )
    )
    full_product = Fraction(1)
    for coefficient in coefficients:
        full_product *= coefficient
    tail_sum = Fraction(0)
    tail_product = Fraction(1)
    for index in range(len(word) - 1, -1, -1):
        tail_sum += tail_product * forcing[index]
        tail_product *= coefficients[index]
    values = [tail_sum / (1 - full_product)]
    for coefficient, source in zip(coefficients[:-1], forcing[:-1], strict=True):
        values.append(coefficient * values[-1] + source)
    return tuple(values)


def analyze_word(
    word: tuple[int, ...],
    *,
    source: str,
    ab_word: tuple[int, ...],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
) -> BridgeRecord:
    """Return one complete bridge record."""
    profile = cyclic_cocycle_profile(word)
    ab_profile = cyclic_cocycle_profile(ab_word)
    ga_choice, hamming_choice, discrepancy_choice = alignment_choices(word, ab_word)
    ga_rotation = ga_choice.rotation
    aligned_ab = rotate(ab_word, ga_rotation)
    aligned_ab_profile = cyclic_cocycle_profile(aligned_ab)
    reconstructed = green_reconstruct(
        word,
        aligned_ab,
        ab_profile=aligned_ab_profile,
    )
    exact_difference = tuple(
        value - reference
        for value, reference in zip(
            profile.fixed_points,
            aligned_ab_profile.fixed_points,
            strict=True,
        )
    )
    floor_w = profile.floor_coordinate
    floor_ab = ab_profile.floor_coordinate
    floor_loss = floor_ab - floor_w
    normalized_loss = floor_loss / floor_ab
    ga_minus = ga_choice.value
    if not isinstance(ga_minus, Fraction):
        raise TypeError("GA alignment must have a fractional value")
    hamming = int(hamming_choice.value)
    discrepancy = int(discrepancy_choice.value)
    zero_defect, one_defect = run_defect_masses(word)
    green_min = min(reconstructed)
    weighted = profile_word(
        word,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
    ).weighted_loss_bits
    return BridgeRecord(
        n=len(word),
        u=sum(word),
        source=source,
        word="".join(map(str, word)),
        ab_word="".join(map(str, ab_word)),
        m_w=fraction_text(floor_w),
        m_A=fraction_text(floor_ab),
        floor_loss=fraction_text(floor_loss),
        normalized_floor_loss=fraction_text(normalized_loss),
        normalized_floor_loss_float=fraction_float(normalized_loss),
        ga_minus=fraction_text(ga_minus),
        ga_minus_float=fraction_float(ga_minus),
        n_ga_minus=fraction_text(len(word) * ga_minus),
        n_ga_minus_float=fraction_float(len(word) * ga_minus),
        ga_rotation=ga_rotation,
        hamming_distance=hamming,
        exchange_distance=hamming // 2,
        hamming_rotation=hamming_choice.rotation,
        cyclic_interval_discrepancy=discrepancy,
        discrepancy_rotation=discrepancy_choice.rotation,
        weighted_loss_bits=weighted,
        zero_run_defect_mass=zero_defect,
        long_one_run_defect_mass=one_defect,
        green_min=fraction_text(green_min),
        green_argmin=reconstructed.index(green_min),
        green_exact_match=int(reconstructed == exact_difference),
        mismatch_01_count=sum(bit == 0 and reference == 1 for bit, reference in zip(word, aligned_ab, strict=True)),
        mismatch_10_count=sum(bit == 1 and reference == 0 for bit, reference in zip(word, aligned_ab, strict=True)),
    )


def sampled_words(
    length: int,
    odd_steps: int,
    *,
    samples: int,
    rng: random.Random,
) -> tuple[tuple[int, ...], ...]:
    """Return a capped deterministic sample of canonical fixed-row necklaces."""
    seen: set[tuple[int, ...]] = set()
    attempts = max(100, samples * 50)
    for _ in range(attempts):
        positions = set(rng.sample(range(length), odd_steps))
        word = canonical_parity_vector(tuple(int(index in positions) for index in range(length)))
        seen.add(word)
        if len(seen) >= samples:
            break
    return tuple(sorted(seen))


def sampled_swap_shell(
    ab_word: tuple[int, ...],
    *,
    radius: int,
    samples: int,
    rng: random.Random,
) -> tuple[tuple[int, ...], ...]:
    """Return a capped deterministic balanced-swap sample around AB."""
    ones = tuple(index for index, bit in enumerate(ab_word) if bit)
    zeros = tuple(index for index, bit in enumerate(ab_word) if not bit)
    max_radius = min(radius, len(ones), len(zeros))
    seen = {canonical_parity_vector(ab_word)}
    attempts = max(100, samples * 50)
    for _ in range(attempts):
        distance = rng.randint(0, max_radius)
        values = list(ab_word)
        for index in rng.sample(ones, distance):
            values[index] = 0
        for index in rng.sample(zeros, distance):
            values[index] = 1
        seen.add(canonical_parity_vector(tuple(values)))
        if len(seen) >= samples:
            break
    return tuple(sorted(seen))


def word_panel(
    length: int,
    odd_steps: int,
    *,
    exact_max_length: int,
    samples: int,
    shell_samples: int,
    shell_radius: int,
    rng: random.Random,
) -> tuple[tuple[str, tuple[int, ...]], ...]:
    """Return deduplicated exact or sampled words with source labels."""
    ab_word = canonical_parity_vector(uniform_ab_parity_vector(length, odd_steps))
    if length <= exact_max_length:
        return tuple(
            ("exact", word)
            for word in exact_necklaces(
                length,
                odd_steps,
                primitive_only=False,
            )
        )
    labeled = [
        ("random", word)
        for word in sampled_words(
            length,
            odd_steps,
            samples=samples,
            rng=rng,
        )
    ]
    labeled.extend(
        ("ab_shell", word)
        for word in sampled_swap_shell(
            ab_word,
            radius=shell_radius,
            samples=shell_samples,
            rng=rng,
        )
    )
    deduped: dict[tuple[int, ...], str] = {}
    for source, word in labeled:
        deduped.setdefault(word, source)
    deduped.setdefault(ab_word, "ab")
    return tuple((source, word) for word, source in sorted(deduped.items()))


def envelope_rows(records: Iterable[BridgeRecord]) -> list[dict[str, object]]:
    """Return lower envelopes by minimum cyclic discrepancy."""
    grouped: dict[tuple[int, int], list[BridgeRecord]] = {}
    for record in records:
        grouped.setdefault((record.n, record.u), []).append(record)
    rows: list[dict[str, object]] = []
    for (n, u), items in sorted(grouped.items()):
        maximum = max(item.cyclic_interval_discrepancy for item in items)
        for threshold in range(maximum + 1):
            eligible = [item for item in items if item.cyclic_interval_discrepancy >= threshold]
            best = min(
                eligible,
                key=lambda item: (
                    item.normalized_floor_loss_float,
                    item.word,
                ),
            )
            rows.append(
                {
                    "n": n,
                    "u": u,
                    "discrepancy_at_least": threshold,
                    "eligible_count": len(eligible),
                    "min_normalized_floor_loss": best.normalized_floor_loss,
                    "min_normalized_floor_loss_float": best.normalized_floor_loss_float,
                    "extremizing_word": best.word,
                    "ga_minus": best.ga_minus,
                    "n_ga_minus": best.n_ga_minus,
                    "weighted_loss_bits": best.weighted_loss_bits,
                }
            )
    return rows


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    """Write a CSV, creating its parent directory."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        if not rows:
            return
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_summary(
    path: Path,
    *,
    records: list[BridgeRecord],
    rows_path: Path,
    envelope_path: Path,
    session_name: str,
    command: str,
    stdout_log: Path,
    stderr_log: Path,
) -> None:
    """Write one compact cross-linked Markdown summary."""
    lines = [
        "# Cycle Bridge Probe Summary",
        "",
        "This probe compares arbitrary fixed-row necklaces with every rotation of",
        "the row's mechanical AB necklace. Small rows are near-critical analogues,",
        "not actual Layer 0 survivors.",
        "",
        f"- Raw records: [`{rows_path.name}`](./{rows_path.name})",
        f"- Discrepancy envelopes: [`{envelope_path.name}`](./{envelope_path.name})",
        f"- Records: `{len(records)}`",
        f"- Green reconstruction exact: `{sum(item.green_exact_match for item in records)}/{len(records)}`",
        f"- Screen session: `{session_name}`",
        f"- Command: `{command}`",
        f"- Standard-output log: `{stdout_log}`",
        f"- Standard-error log: `{stderr_log}`",
        f"- Status: `screen -ls; tail -n 40 {stderr_log}`",
        "",
        "| row | records | max discrepancy | min non-AB normalized loss | min non-AB nG_A^- |",
        "|---|---:|---:|---:|---:|",
    ]
    grouped: dict[tuple[int, int], list[BridgeRecord]] = {}
    for record in records:
        grouped.setdefault((record.n, record.u), []).append(record)
    for row, items in sorted(grouped.items()):
        non_ab = [item for item in items if item.normalized_floor_loss_float > 0]
        min_loss = min(
            (item.normalized_floor_loss_float for item in non_ab),
            default=0.0,
        )
        min_ga = min((item.n_ga_minus_float for item in non_ab), default=0.0)
        lines.append(
            f"| `{row}` | {len(items)} | "
            f"{max(item.cyclic_interval_discrepancy for item in items)} | "
            f"{min_loss:.8g} | {min_ga:.8g} |"
        )
    lines.extend(
        [
            "",
            "Alignment is metric-specific. Green reconstruction uses the",
            "$G_A^-$-minimizing AB rotation with the smallest-index tie break.",
            "",
        ]
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines))


def validate_row(row: tuple[int, int]) -> None:
    """Reject rows outside the positive-denominator AB block strip."""
    n, u = row
    if not 1 <= u < n:
        raise ValueError("rows require 1 <= u < n")
    if 2**n <= 3**u:
        raise ValueError(f"row {row} must have positive denominator")
    v = n - u
    if not v <= u < 2 * v:
        raise ValueError(f"row {row} must lie in the AB block strip")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--exact-max-length", type=int, default=24)
    parser.add_argument("--samples", type=int, default=2_000)
    parser.add_argument("--shell-samples", type=int, default=2_000)
    parser.add_argument("--shell-radius", type=int, default=4)
    parser.add_argument("--seed", type=int, default=20260708)
    parser.add_argument("--progress-every", type=int, default=250)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    parser.add_argument("--session-name", default="cycle_bridge")
    args = parser.parse_args()
    if (
        min(
            args.exact_max_length,
            args.samples,
            args.shell_samples,
            args.progress_every,
        )
        <= 0
    ):
        raise SystemExit("length, sample, and progress parameters must be positive")
    if args.shell_radius < 0:
        raise SystemExit("--shell-radius must be nonnegative")

    rows = tuple(args.row or DEFAULT_ROWS)
    for row in rows:
        validate_row(row)
    rng = random.Random(args.seed)
    records: list[BridgeRecord] = []
    started = time.monotonic()
    print(
        f"[start] rows={rows} exact_max_length={args.exact_max_length} seed={args.seed}",
        flush=True,
    )
    for n, u in rows:
        ab_word = canonical_parity_vector(uniform_ab_parity_vector(n, u))
        ab_weight, ab_prefixes = ab_profile_context(ab_word)
        panel = word_panel(
            n,
            u,
            exact_max_length=args.exact_max_length,
            samples=args.samples,
            shell_samples=args.shell_samples,
            shell_radius=args.shell_radius,
            rng=rng,
        )
        print(f"[row] n={n} u={u} words={len(panel)}", flush=True)
        for index, (source, word) in enumerate(panel, start=1):
            records.append(
                analyze_word(
                    word,
                    source=source,
                    ab_word=ab_word,
                    ab_weight=ab_weight,
                    ab_prefixes=ab_prefixes,
                )
            )
            if index % args.progress_every == 0 or index == len(panel):
                print(
                    f"[progress] n={n} u={u} completed={index}/{len(panel)} elapsed={time.monotonic() - started:.1f}s",
                    flush=True,
                )

    rows_path = args.output_prefix.with_name(f"{args.output_prefix.name}_rows.csv")
    envelope_path = args.output_prefix.with_name(f"{args.output_prefix.name}_envelopes.csv")
    summary_path = args.output_prefix.with_name(f"{args.output_prefix.name}_summary.md")
    stdout_log = args.output_prefix.with_name(f"{args.output_prefix.name}.stdout.log")
    stderr_log = args.output_prefix.with_name(f"{args.output_prefix.name}.stderr.log")
    write_csv(rows_path, [asdict(record) for record in records])
    write_csv(envelope_path, envelope_rows(records))
    write_summary(
        summary_path,
        records=records,
        rows_path=rows_path,
        envelope_path=envelope_path,
        session_name=args.session_name,
        command=f"uv run python {shlex.join(sys.argv)}",
        stdout_log=stdout_log,
        stderr_log=stderr_log,
    )
    for path in (rows_path, envelope_path, summary_path):
        print(f"[saved] {path}", flush=True)
    print(
        f"[done] records={len(records)} elapsed={time.monotonic() - started:.1f}s",
        flush=True,
    )


if __name__ == "__main__":
    main()
