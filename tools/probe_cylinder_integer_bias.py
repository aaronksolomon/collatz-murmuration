"""Compare integer-supplied and symbolic completions inside rooted cylinders."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import random
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import accelerated_integer_excursion, minimum_reciprocal_prefix_weight
from collatz.cycles import uniform_ab_parity_vector
from tools.adversarial_trace_floor import candidate_for_window
from tools.probe_candidate_lorenz_frontier import low_rho_positions, score_word, selected_lorenz
from tools.probe_cylinder_extension_tail import CylinderSpec, named_h6_specs, random_completion
from tools.probe_cylinder_residue_supply import bits
from tools.probe_torus_closure_metrics import (
    contribution_share,
    odd_step_values,
    torus_target,
    xi_for_odd_values,
)
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word, rotate
from tools.run_adversarial_trace_grid import chunked
from tools.survey_integer_near_cycles import BitScan, parse_bit_scan, parse_row, seeds_for_scan

LORENZ_PREFIX_SIZES = (1, 2, 3, 5, 8)
LOW_RHO_DISPLACEMENT_COUNT = 8


@dataclass(frozen=True)
class WordMetrics:
    """Placement metrics for a canonical rooted word."""

    loss: float
    floor_ratio: float
    lead_zero_steps: int
    early_share_16: float
    early_share_32: float
    lorenz_residual_max: float
    lorenz_residual_k: int
    low_rho_disp_l1: int
    low_rho_disp_linf: int
    low_count_1_1: int
    low_count_1_5: int
    low_count_2: int
    xi_ratio: float | None = None
    xi_gap: float | None = None
    xi_top1_share: float | None = None
    xi_top5_share: float | None = None


@dataclass(frozen=True)
class BiasStats:
    """Integer-vs-symbolic comparison for one cylinder."""

    spec: CylinderSpec
    integer_count: int
    symbolic_count: int
    integer_loss_q50: float | None
    symbolic_loss_q50: float | None
    integer_loss_q90: float | None
    symbolic_loss_q90: float | None
    integer_floor_q50: float | None
    symbolic_floor_q50: float | None
    integer_floor_q90: float | None
    symbolic_floor_q90: float | None
    integer_loss3_rate: float | None
    symbolic_loss3_rate: float | None
    integer_floor15_rate: float | None
    symbolic_floor15_rate: float | None
    integer_residual_q50: float | None
    symbolic_residual_q50: float | None
    integer_residual_q90: float | None
    symbolic_residual_q90: float | None
    integer_residual_positive_rate: float | None
    symbolic_residual_positive_rate: float | None
    integer_low_disp_l1_q50: float | None
    symbolic_low_disp_l1_q50: float | None
    integer_low_disp_l1_q90: float | None
    symbolic_low_disp_l1_q90: float | None
    integer_low_count_1_5_q50: float | None
    symbolic_low_count_1_5_q50: float | None
    integer_xi_ratio_q50: float | None
    integer_xi_ratio_q90: float | None
    integer_xi_top1_q50: float | None
    integer_xi_top1_q90: float | None


def signed_cyclic_delta(value: int, target: int, length: int) -> int:
    """Return the shortest signed cyclic displacement from target to value."""
    delta = (value - target) % length
    if delta > length // 2:
        delta -= length
    return delta


def low_rho_displacement_summary(
    word: tuple[int, ...],
    *,
    ab_word: tuple[int, ...],
    count: int,
) -> tuple[int, int]:
    """Return L1 and Linf rankwise low-rho displacement from AB."""
    length = len(word)
    limit = min(count, length)
    word_positions = low_rho_positions(word, limit)
    ab_positions = low_rho_positions(ab_word, limit)
    displacements = tuple(
        signed_cyclic_delta(word_position, ab_position, length)
        for word_position, ab_position in zip(word_positions, ab_positions, strict=True)
    )
    return sum(abs(value) for value in displacements), max(
        (abs(value) for value in displacements),
        default=0,
    )


def danger_metrics(
    word: tuple[int, ...],
    *,
    ab_word: tuple[int, ...],
    ab_weight: float,
    ab_lorenz_record,
) -> tuple[float, int, int, int, int, int, int]:
    """Return Lorenz residual and low-rho displacement diagnostics."""
    record = score_word(word, ab_word=ab_word, ab_weight=ab_weight)
    residuals = tuple(
        (
            prefix_size,
            record.floor_ratio * selected_lorenz(record, prefix_size)
            - selected_lorenz(ab_lorenz_record, prefix_size),
        )
        for prefix_size in LORENZ_PREFIX_SIZES
    )
    residual_k, residual_max = max(residuals, key=lambda item: item[1])
    disp_l1, disp_linf = low_rho_displacement_summary(
        word,
        ab_word=ab_word,
        count=LOW_RHO_DISPLACEMENT_COUNT,
    )
    return (
        residual_max,
        residual_k,
        disp_l1,
        disp_linf,
        record.low_count_1_1,
        record.low_count_1_5,
        record.low_count_2,
    )


def base_metrics(
    word: tuple[int, ...],
    *,
    ab_word: tuple[int, ...],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    ab_lorenz_record,
) -> WordMetrics:
    """Return placement and danger metrics for a word."""
    profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    (
        lorenz_residual_max,
        lorenz_residual_k,
        low_rho_disp_l1,
        low_rho_disp_linf,
        low_count_1_1,
        low_count_1_5,
        low_count_2,
    ) = danger_metrics(
        word,
        ab_word=ab_word,
        ab_weight=ab_weight,
        ab_lorenz_record=ab_lorenz_record,
    )
    return WordMetrics(
        loss=profile.weighted_loss_bits,
        floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
        lead_zero_steps=profile.lead_zero_steps,
        early_share_16=profile.early_share_16,
        early_share_32=profile.early_share_32,
        lorenz_residual_max=lorenz_residual_max,
        lorenz_residual_k=lorenz_residual_k,
        low_rho_disp_l1=low_rho_disp_l1,
        low_rho_disp_linf=low_rho_disp_linf,
        low_count_1_1=low_count_1_1,
        low_count_1_5=low_count_1_5,
        low_count_2=low_count_2,
    )


def canonical_matches(
    word: tuple[int, ...],
    spec: CylinderSpec,
    *,
    ab_word: tuple[int, ...],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    ab_lorenz_record,
) -> tuple[bool, WordMetrics | None]:
    """Return whether `word` canonicalizes to the target cylinder and metrics."""
    profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    rooted = rotate(word, profile.minimum_root)
    if rooted[: len(spec.outgoing)] != spec.outgoing:
        return False, None
    if rooted[-len(spec.incoming) :] != spec.incoming:
        return False, None
    return True, base_metrics(
        word,
        ab_word=ab_word,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        ab_lorenz_record=ab_lorenz_record,
    )


def canonical_key_and_metric(
    word: tuple[int, ...],
    *,
    incoming_depth: int,
    outgoing_depth: int,
    ab_word: tuple[int, ...],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    ab_lorenz_record,
) -> tuple[tuple[tuple[int, ...], tuple[int, ...]], WordMetrics]:
    """Return the Haar-rooted cylinder key and placement metrics for a word."""
    profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    rooted = rotate(word, profile.minimum_root)
    return (
        (rooted[-incoming_depth:], rooted[:outgoing_depth]),
        base_metrics(
            word,
            ab_word=ab_word,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
            ab_lorenz_record=ab_lorenz_record,
        ),
    )


def metric_with_torus(
    *,
    base: WordMetrics,
    values: tuple[int, ...],
    word: tuple[int, ...],
    row: tuple[int, int],
) -> WordMetrics:
    """Attach torus closure classifier fields to an integer-window metric."""
    xi, xi_contributions = xi_for_odd_values(odd_step_values(values, word))
    target = torus_target(row)
    return WordMetrics(
        loss=base.loss,
        floor_ratio=base.floor_ratio,
        lead_zero_steps=base.lead_zero_steps,
        early_share_16=base.early_share_16,
        early_share_32=base.early_share_32,
        lorenz_residual_max=base.lorenz_residual_max,
        lorenz_residual_k=base.lorenz_residual_k,
        low_rho_disp_l1=base.low_rho_disp_l1,
        low_rho_disp_linf=base.low_rho_disp_linf,
        low_count_1_1=base.low_count_1_1,
        low_count_1_5=base.low_count_1_5,
        low_count_2=base.low_count_2,
        xi_ratio=xi / target if target else float("inf"),
        xi_gap=xi - target,
        xi_top1_share=contribution_share(xi_contributions, 1),
        xi_top5_share=contribution_share(xi_contributions, 5),
    )


def scan_integer_metrics(
    spec: CylinderSpec,
    *,
    scans: tuple[BitScan, ...],
    max_steps: int,
    floor_bits: int | None,
    rng: random.Random,
) -> tuple[int, int, tuple[WordMetrics, ...]]:
    """Scan actual integer windows and keep metrics matching a cylinder."""
    ab_word = uniform_ab_parity_vector(*spec.row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    stop_below = (1 << floor_bits) if floor_bits is not None else None
    length, _odd_steps = spec.row
    seen = 0
    eligible = 0
    metrics: list[WordMetrics] = []
    ab_lorenz_record = score_word(ab_word, ab_word=ab_word, ab_weight=ab_weight)
    total_samples = sum(scan.samples or 0 for scan in scans)
    for scan in scans:
        for seed_chunk in chunked(seeds_for_scan(scan, odd_only=True, rng=rng), 10_000):
            for seed in seed_chunk:
                seen += 1
                values, _returned = accelerated_integer_excursion(
                    seed,
                    max_steps=max_steps,
                    stop_below=stop_below,
                )
                if len(values) <= length:
                    continue
                eligible += 1
                for left_index in range(len(values) - length):
                    candidate = candidate_for_window(
                        seed=seed,
                        values=values,
                        left_index=left_index,
                        row=spec.row,
                        ab_word=ab_word,
                        ab_weight=ab_weight,
                    )
                    if candidate is None:
                        continue
                    matched, metric = canonical_matches(
                        candidate.word,
                        spec,
                        ab_word=ab_word,
                        ab_weight=ab_weight,
                        ab_prefixes=ab_prefixes,
                        ab_lorenz_record=ab_lorenz_record,
                    )
                    if matched and metric is not None:
                        metrics.append(
                            metric_with_torus(
                                base=metric,
                                values=values[left_index : left_index + length + 1],
                                word=candidate.word,
                                row=spec.row,
                            )
                        )
            print(f"PROGRESS {seen}/{total_samples}", flush=True)
    return seen, eligible, tuple(metrics)


def scan_integer_metrics_for_specs(  # noqa: C901
    specs: tuple[CylinderSpec, ...],
    *,
    scans: tuple[BitScan, ...],
    max_steps: int,
    floor_bits: int | None,
    rng: random.Random,
) -> tuple[int, int, dict[CylinderSpec, tuple[WordMetrics, ...]]]:
    """Scan actual integer windows once and bucket metrics by cylinder spec."""
    if not specs:
        return 0, 0, {}
    row = specs[0].row
    if any(spec.row != row for spec in specs):
        raise ValueError("all specs must use the same row")
    incoming_depth = len(specs[0].incoming)
    outgoing_depth = len(specs[0].outgoing)
    if any(
        len(spec.incoming) != incoming_depth or len(spec.outgoing) != outgoing_depth
        for spec in specs
    ):
        raise ValueError("all specs must use the same cylinder depths")

    spec_by_key = {(spec.incoming, spec.outgoing): spec for spec in specs}
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_lorenz_record = score_word(ab_word, ab_word=ab_word, ab_weight=ab_weight)
    stop_below = (1 << floor_bits) if floor_bits is not None else None
    length, _odd_steps = row
    seen = 0
    eligible = 0
    metrics: dict[CylinderSpec, list[WordMetrics]] = defaultdict(list)
    total_samples = sum(scan.samples or 0 for scan in scans)
    for scan in scans:
        for seed_chunk in chunked(seeds_for_scan(scan, odd_only=True, rng=rng), 10_000):
            for seed in seed_chunk:
                seen += 1
                values, _returned = accelerated_integer_excursion(
                    seed,
                    max_steps=max_steps,
                    stop_below=stop_below,
                )
                if len(values) <= length:
                    continue
                eligible += 1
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
                    key, metric = canonical_key_and_metric(
                        candidate.word,
                        incoming_depth=incoming_depth,
                        outgoing_depth=outgoing_depth,
                        ab_word=ab_word,
                        ab_weight=ab_weight,
                        ab_prefixes=ab_prefixes,
                        ab_lorenz_record=ab_lorenz_record,
                    )
                    spec = spec_by_key.get(key)
                    if spec is not None:
                        metrics[spec].append(
                            metric_with_torus(
                                base=metric,
                                values=values[left_index : left_index + length + 1],
                                word=candidate.word,
                                row=row,
                            )
                        )
            print(f"PROGRESS {seen}/{total_samples}", flush=True)
    return seen, eligible, {spec: tuple(metrics[spec]) for spec in specs}


def sample_symbolic_metrics(
    spec: CylinderSpec,
    *,
    samples: int,
    rng: random.Random,
    progress_interval: int | None = None,
) -> tuple[WordMetrics, ...]:
    """Sample symbolic completions and keep canonical matches."""
    ab_word = uniform_ab_parity_vector(*spec.row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_lorenz_record = score_word(ab_word, ab_word=ab_word, ab_weight=ab_weight)
    metrics: list[WordMetrics] = []
    for index in range(1, samples + 1):
        matched, metric = canonical_matches(
            random_completion(spec, rng=rng),
            spec,
            ab_word=ab_word,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
            ab_lorenz_record=ab_lorenz_record,
        )
        if matched and metric is not None:
            metrics.append(metric)
        if progress_interval is not None and index % progress_interval == 0:
            print(
                f"SYMBOLIC {spec.label} {index}/{samples} kept={len(metrics)}",
                flush=True,
            )
    return tuple(metrics)


def quantile(values: tuple[float, ...], fraction: float) -> float | None:
    """Return nearest-rank quantile."""
    if not values:
        return None
    ordered = sorted(values)
    return ordered[round(fraction * (len(ordered) - 1))]


def rate(values: tuple[float, ...], predicate_value: float, *, at_most: bool) -> float | None:
    """Return threshold rate for values."""
    if not values:
        return None
    if at_most:
        return sum(value <= predicate_value for value in values) / len(values)
    return sum(value >= predicate_value for value in values) / len(values)


def summarize(
    spec: CylinderSpec,
    integer: tuple[WordMetrics, ...],
    symbolic: tuple[WordMetrics, ...],
) -> BiasStats:
    """Summarize integer-vs-symbolic metric distributions."""
    integer_loss = tuple(metric.loss for metric in integer)
    symbolic_loss = tuple(metric.loss for metric in symbolic)
    integer_floor = tuple(metric.floor_ratio for metric in integer)
    symbolic_floor = tuple(metric.floor_ratio for metric in symbolic)
    integer_residual = tuple(metric.lorenz_residual_max for metric in integer)
    symbolic_residual = tuple(metric.lorenz_residual_max for metric in symbolic)
    integer_low_disp_l1 = tuple(float(metric.low_rho_disp_l1) for metric in integer)
    symbolic_low_disp_l1 = tuple(float(metric.low_rho_disp_l1) for metric in symbolic)
    integer_low_count_1_5 = tuple(float(metric.low_count_1_5) for metric in integer)
    symbolic_low_count_1_5 = tuple(float(metric.low_count_1_5) for metric in symbolic)
    integer_xi_ratio = tuple(
        metric.xi_ratio for metric in integer if metric.xi_ratio is not None
    )
    integer_xi_top1 = tuple(
        metric.xi_top1_share for metric in integer if metric.xi_top1_share is not None
    )
    return BiasStats(
        spec=spec,
        integer_count=len(integer),
        symbolic_count=len(symbolic),
        integer_loss_q50=quantile(integer_loss, 0.5),
        symbolic_loss_q50=quantile(symbolic_loss, 0.5),
        integer_loss_q90=quantile(integer_loss, 0.9),
        symbolic_loss_q90=quantile(symbolic_loss, 0.9),
        integer_floor_q50=quantile(integer_floor, 0.5),
        symbolic_floor_q50=quantile(symbolic_floor, 0.5),
        integer_floor_q90=quantile(integer_floor, 0.9),
        symbolic_floor_q90=quantile(symbolic_floor, 0.9),
        integer_loss3_rate=rate(integer_loss, 3.0, at_most=True),
        symbolic_loss3_rate=rate(symbolic_loss, 3.0, at_most=True),
        integer_floor15_rate=rate(integer_floor, 0.15, at_most=False),
        symbolic_floor15_rate=rate(symbolic_floor, 0.15, at_most=False),
        integer_residual_q50=quantile(integer_residual, 0.5),
        symbolic_residual_q50=quantile(symbolic_residual, 0.5),
        integer_residual_q90=quantile(integer_residual, 0.9),
        symbolic_residual_q90=quantile(symbolic_residual, 0.9),
        integer_residual_positive_rate=rate(integer_residual, 0.0, at_most=False),
        symbolic_residual_positive_rate=rate(symbolic_residual, 0.0, at_most=False),
        integer_low_disp_l1_q50=quantile(integer_low_disp_l1, 0.5),
        symbolic_low_disp_l1_q50=quantile(symbolic_low_disp_l1, 0.5),
        integer_low_disp_l1_q90=quantile(integer_low_disp_l1, 0.9),
        symbolic_low_disp_l1_q90=quantile(symbolic_low_disp_l1, 0.9),
        integer_low_count_1_5_q50=quantile(integer_low_count_1_5, 0.5),
        symbolic_low_count_1_5_q50=quantile(symbolic_low_count_1_5, 0.5),
        integer_xi_ratio_q50=quantile(integer_xi_ratio, 0.5),
        integer_xi_ratio_q90=quantile(integer_xi_ratio, 0.9),
        integer_xi_top1_q50=quantile(integer_xi_top1, 0.5),
        integer_xi_top1_q90=quantile(integer_xi_top1, 0.9),
    )


def fmt(value: float | None) -> str:
    """Format an optional float."""
    return "" if value is None else f"{value:.4g}"


def print_report(
    *,
    row: tuple[int, int],
    seen: int,
    eligible: int,
    symbolic_samples: int,
    stats: tuple[BiasStats, ...],
    completed_specs: int | None = None,
    total_specs: int | None = None,
) -> None:
    """Print a markdown report."""
    print("# Cylinder Integer Bias Probe")
    print()
    print(f"row: ({row[0]},{row[1]})")
    print(f"integer seen: {seen}")
    print(f"integer eligible: {eligible}")
    print(f"symbolic attempted per cylinder: {symbolic_samples}")
    if completed_specs is not None and total_specs is not None:
        print(f"completed cylinder specs: {completed_specs}/{total_specs}")
    print()
    print(
        "| label | incoming | outgoing | int n | sym n | int loss q50/q90 | "
        "sym loss q50/q90 | int floor q50/q90 | sym floor q50/q90 | "
        "int loss<=3 | sym loss<=3 | int floor>=0.15 | sym floor>=0.15 | "
        "int max residual q50/q90 | sym max residual q50/q90 | "
        "int residual>=0 | sym residual>=0 | int low-disp L1 q50/q90 | "
        "sym low-disp L1 q50/q90 | int/sym N1.5 q50 | "
        "int Xi/R q50/q90 | int Xi top1 q50/q90 |"
    )
    print(
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
        "---:|---:|---:|---:|---:|---:|---:|---:|"
    )
    for stat in stats:
        spec = stat.spec
        print(
            f"| {spec.label} | `{bits(spec.incoming)}` | `{bits(spec.outgoing)}` | "
            f"{stat.integer_count} | {stat.symbolic_count} | "
            f"{fmt(stat.integer_loss_q50)}/{fmt(stat.integer_loss_q90)} | "
            f"{fmt(stat.symbolic_loss_q50)}/{fmt(stat.symbolic_loss_q90)} | "
            f"{fmt(stat.integer_floor_q50)}/{fmt(stat.integer_floor_q90)} | "
            f"{fmt(stat.symbolic_floor_q50)}/{fmt(stat.symbolic_floor_q90)} | "
            f"{fmt(stat.integer_loss3_rate)} | {fmt(stat.symbolic_loss3_rate)} | "
            f"{fmt(stat.integer_floor15_rate)} | {fmt(stat.symbolic_floor15_rate)} | "
            f"{fmt(stat.integer_residual_q50)}/{fmt(stat.integer_residual_q90)} | "
            f"{fmt(stat.symbolic_residual_q50)}/{fmt(stat.symbolic_residual_q90)} | "
            f"{fmt(stat.integer_residual_positive_rate)} | "
            f"{fmt(stat.symbolic_residual_positive_rate)} | "
            f"{fmt(stat.integer_low_disp_l1_q50)}/{fmt(stat.integer_low_disp_l1_q90)} | "
            f"{fmt(stat.symbolic_low_disp_l1_q50)}/{fmt(stat.symbolic_low_disp_l1_q90)} | "
            f"{fmt(stat.integer_low_count_1_5_q50)}/{fmt(stat.symbolic_low_count_1_5_q50)} | "
            f"{fmt(stat.integer_xi_ratio_q50)}/{fmt(stat.integer_xi_ratio_q90)} | "
            f"{fmt(stat.integer_xi_top1_q50)}/{fmt(stat.integer_xi_top1_q90)} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, required=True)
    parser.add_argument("--scan", action="append", type=parse_bit_scan)
    parser.add_argument("--max-steps", type=int, default=26_000)
    parser.add_argument("--floor-bits", type=int)
    parser.add_argument("--symbolic-samples", type=int, default=20_000)
    parser.add_argument("--symbolic-progress-interval", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=20260605)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.symbolic_samples <= 0:
        raise SystemExit("--symbolic-samples must be positive")
    if args.symbolic_progress_interval < 0:
        raise SystemExit("--symbolic-progress-interval must be non-negative")

    rng = random.Random(args.seed)
    specs = tuple(spec for spec in named_h6_specs() if spec.row == args.row)
    if not specs:
        raise SystemExit("no named H6 specs for row")

    scans = tuple(args.scan or (BitScan(38, 96, samples=20_000),))
    seen, eligible, integer_by_spec = scan_integer_metrics_for_specs(
        specs,
        scans=scans,
        max_steps=args.max_steps,
        floor_bits=args.floor_bits,
        rng=rng,
    )
    stats = []
    for index, spec in enumerate(specs, start=1):
        print(f"SYMBOLIC SPEC {index}/{len(specs)} {spec.label}", flush=True)
        symbolic = sample_symbolic_metrics(
            spec,
            samples=args.symbolic_samples,
            rng=rng,
            progress_interval=args.symbolic_progress_interval or None,
        )
        stats.append(summarize(spec, integer_by_spec[spec], symbolic))
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            with args.output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(
                handle
            ):
                print_report(
                    row=args.row,
                    seen=seen,
                    eligible=eligible,
                    symbolic_samples=args.symbolic_samples,
                    stats=tuple(stats),
                    completed_specs=index,
                    total_specs=len(specs),
                )
            print(f"PARTIAL wrote report: {args.output} ({index}/{len(specs)})", flush=True)
    if args.output:
        with args.output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(
                row=args.row,
                seen=seen,
                eligible=eligible,
                symbolic_samples=args.symbolic_samples,
                stats=tuple(stats),
                completed_specs=len(stats),
                total_specs=len(specs),
            )
        print(f"wrote report: {args.output}")
    else:
        print_report(
            row=args.row,
            seen=seen,
            eligible=eligible,
            symbolic_samples=args.symbolic_samples,
            stats=tuple(stats),
            completed_specs=len(stats),
            total_specs=len(specs),
        )


if __name__ == "__main__":
    main()
