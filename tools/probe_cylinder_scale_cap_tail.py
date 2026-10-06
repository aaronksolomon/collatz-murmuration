"""Replay scale/cap diagnostics inside fixed two-sided cylinders."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import random
from dataclasses import dataclass
from math import log2
from pathlib import Path
from typing import Callable, Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import row_min_odd_cap
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_cylinder_extension_tail import (
    CylinderSpec,
    named_h6_specs,
    random_completion,
    random_matched_spec,
)
from tools.probe_cylinder_residue_supply import bits
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord, score_word
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word, rotate
from tools.survey_integer_near_cycles import parse_row

CohortPredicate = Callable[[ScaleCapRecord], bool]
COHORTS: tuple[tuple[str, CohortPredicate], ...] = (
    ("all", lambda _record: True),
    (
        "floor>=0.15 & loss<=3",
        lambda record: record.floor_ratio >= 0.15 and record.weighted_loss_bits <= 3.0,
    ),
    (
        "floor>=0.20 & loss<=2.5",
        lambda record: record.floor_ratio >= 0.20 and record.weighted_loss_bits <= 2.5,
    ),
)


@dataclass
class RowContext:
    """Reusable row constants for scale/cap scoring."""

    ab_weight: float
    ab_prefixes: tuple[float, ...]
    row_cap_bits: float
    profile_cap_cache: dict[tuple[int, ...], float]


@dataclass(frozen=True)
class CylinderScaleCapRecords:
    """Raw, root-minimum, and canonical scale/cap records for one cylinder."""

    spec: CylinderSpec
    samples: int
    raw: tuple[ScaleCapRecord, ...]
    root_min: tuple[ScaleCapRecord, ...]
    canonical: tuple[ScaleCapRecord, ...]


@dataclass(frozen=True)
class MetricSummary:
    """Quantile summary for a scale/cap record cohort."""

    count: int
    floor: tuple[float | None, float | None, float | None]
    loss: tuple[float | None, float | None, float | None]
    candidate_min: tuple[float | None, float | None, float | None]
    profile_slack: tuple[float | None, float | None, float | None]
    top5: tuple[float | None, float | None, float | None]
    low_count_2: tuple[float | None, float | None, float | None]
    gap_bounds: tuple[tuple[float | None, float | None, float | None], ...]


def row_context(row: tuple[int, int]) -> RowContext:
    """Build cached row constants for one fixed row."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    return RowContext(
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        row_cap_bits=log2(row_min_odd_cap(*row)),
        profile_cap_cache={},
    )


def quantile(values: tuple[float, ...], fraction: float) -> float | None:
    """Return nearest-rank quantile, or ``None`` for an empty collection."""
    if not values:
        return None
    ordered = sorted(values)
    return ordered[round(fraction * (len(ordered) - 1))]


def triple(values: Iterable[float]) -> tuple[float | None, float | None, float | None]:
    """Return q50/q90/top triple."""
    collected = tuple(values)
    return (
        quantile(collected, 0.5),
        quantile(collected, 0.9),
        quantile(collected, 1.0),
    )


def rate(records: tuple[ScaleCapRecord, ...], predicate: CohortPredicate) -> float | None:
    """Return the rate of records matching a predicate."""
    if not records:
        return None
    return sum(1 for record in records if predicate(record)) / len(records)


def summarize_records(
    records: tuple[ScaleCapRecord, ...],
    *,
    gap_bits: tuple[float, ...],
) -> MetricSummary:
    """Summarize one record cohort."""
    return MetricSummary(
        count=len(records),
        floor=triple(record.floor_ratio for record in records),
        loss=triple(record.weighted_loss_bits for record in records),
        candidate_min=triple(record.candidate_min_bits for record in records),
        profile_slack=triple(record.profile_slack_bits for record in records),
        top5=triple(record.candidate_top5_share for record in records),
        low_count_2=triple(float(record.low_count_2) for record in records),
        gap_bounds=tuple(
            triple(record.profile_bound_by_gap[index] for record in records)
            for index, _gap in enumerate(gap_bits)
        ),
    )


def score_spec(
    spec: CylinderSpec,
    *,
    samples: int,
    rng: random.Random,
    context: RowContext,
    gap_bits: tuple[float, ...],
) -> CylinderScaleCapRecords:
    """Sample symbolic completions and bucket scale/cap metrics by root status."""
    raw: list[ScaleCapRecord] = []
    root_min: list[ScaleCapRecord] = []
    canonical: list[ScaleCapRecord] = []
    for _ in range(samples):
        word = random_completion(spec, rng=rng)
        profile = profile_word(
            word,
            ab_weight=context.ab_weight,
            ab_prefixes=context.ab_prefixes,
        )
        record = score_word(
            word,
            row=spec.row,
            ab_weight=context.ab_weight,
            ab_prefixes=context.ab_prefixes,
            row_cap_bits=context.row_cap_bits,
            gap_bits=gap_bits,
            profile_cap_cache=context.profile_cap_cache,
        )
        raw.append(record)
        if profile.minimum_root == 0:
            root_min.append(record)
        rooted = rotate(word, profile.minimum_root)
        if rooted[: len(spec.outgoing)] == spec.outgoing and rooted[-len(spec.incoming) :] == (
            spec.incoming
        ):
            canonical.append(record)
    return CylinderScaleCapRecords(
        spec=spec,
        samples=samples,
        raw=tuple(raw),
        root_min=tuple(root_min),
        canonical=tuple(canonical),
    )


def root_min_hits(
    spec: CylinderSpec,
    *,
    samples: int,
    rng: random.Random,
) -> int:
    """Return a quick Haar-minimum hit count for a candidate control cylinder."""
    context = row_context(spec.row)
    hits = 0
    for _ in range(samples):
        word = random_completion(spec, rng=rng)
        profile = profile_word(
            word,
            ab_weight=context.ab_weight,
            ab_prefixes=context.ab_prefixes,
        )
        if profile.minimum_root == 0:
            hits += 1
    return hits


def random_root_visible_matched_spec(
    spec: CylinderSpec,
    *,
    rng: random.Random,
    label: str,
    pilot_samples: int,
    min_root_hits: int,
    max_attempts: int,
) -> CylinderSpec:
    """Return a matched control with at least a small observed root-min rate."""
    if pilot_samples <= 0:
        raise ValueError("pilot_samples must be positive")
    if min_root_hits < 0:
        raise ValueError("min_root_hits must be non-negative")
    if max_attempts <= 0:
        raise ValueError("max_attempts must be positive")
    for attempt in range(1, max_attempts + 1):
        candidate = random_matched_spec(
            spec,
            rng=rng,
            label=f"{label} attempt-{attempt}",
        )
        hits = root_min_hits(candidate, samples=pilot_samples, rng=rng)
        if hits >= min_root_hits:
            return CylinderSpec(
                label=f"{label} root-visible-{hits}/{pilot_samples}",
                row=candidate.row,
                incoming=candidate.incoming,
                outgoing=candidate.outgoing,
            )
    raise RuntimeError(
        f"failed to find root-visible matched control after {max_attempts} attempts"
    )


def expand_specs(
    specs: tuple[CylinderSpec, ...],
    *,
    matched_controls: int,
    rng: random.Random,
    root_visible_controls: bool = False,
    control_pilot_samples: int = 500,
    control_min_root_hits: int = 1,
    control_max_attempts: int = 100,
) -> tuple[CylinderSpec, ...]:
    """Add same-block-one-count matched controls after each named cylinder."""
    expanded: list[CylinderSpec] = []
    for spec in specs:
        expanded.append(spec)
        for index in range(matched_controls):
            label = f"{spec.label} matched-control-{index + 1}"
            if root_visible_controls:
                control = random_root_visible_matched_spec(
                    spec,
                    rng=rng,
                    label=label,
                    pilot_samples=control_pilot_samples,
                    min_root_hits=control_min_root_hits,
                    max_attempts=control_max_attempts,
                )
            else:
                control = random_matched_spec(spec, rng=rng, label=label)
            expanded.append(control)
    return tuple(expanded)


def population(records: CylinderScaleCapRecords, name: str) -> tuple[ScaleCapRecord, ...]:
    """Return a named record population."""
    if name == "raw":
        return records.raw
    if name == "root-min":
        return records.root_min
    if name == "canonical":
        return records.canonical
    raise ValueError(f"unknown population: {name}")


def fmt(value: float | None) -> str:
    """Format optional scalar output."""
    return "" if value is None else f"{value:.4g}"


def fmt_triple(values: tuple[float | None, float | None, float | None]) -> str:
    """Format q50/q90/top output."""
    return "/".join(fmt(value) for value in values)


def print_report(
    *,
    rows: tuple[tuple[int, int], ...],
    samples: int,
    matched_controls: int,
    gap_bits: tuple[float, ...],
    results: tuple[CylinderScaleCapRecords, ...],
) -> None:
    """Print a markdown cylinder-conditioned scale/cap report."""
    print("# Cylinder-Conditioned Scale/Cap Tail Probe")
    print()
    print(f"rows: {', '.join(f'({row[0]},{row[1]})' for row in rows)}")
    print(f"samples per cylinder: {samples}")
    print(f"matched controls per named cylinder: {matched_controls}")
    print(f"imposed scale gaps: {', '.join(f'{gap:g}' for gap in gap_bits)}")
    print()
    print(
        "Populations: `raw` fixes the cylinder at index 0, `root-min` keeps only "
        "samples whose Haar minimum is index 0, and `canonical` keeps samples "
        "that Haar-root back to the same cylinder."
    )
    print()
    print("## Tail Rates")
    print()
    print(
        "| label | row | incoming | outgoing | population | n | loss<=3 | "
        "floor>=0.15 | floor>=0.15 & loss<=3 | floor>=0.20 & loss<=2.5 |"
    )
    print("|---|---|---|---|---|---:|---:|---:|---:|---:|")
    for result in results:
        spec = result.spec
        for pop_name in ("raw", "root-min", "canonical"):
            records = population(result, pop_name)
            print(
                f"| {spec.label} | {spec.row} | `{bits(spec.incoming)}` | "
                f"`{bits(spec.outgoing)}` | {pop_name} | {len(records)} | "
                f"{fmt(rate(records, lambda record: record.weighted_loss_bits <= 3.0))} | "
                f"{fmt(rate(records, lambda record: record.floor_ratio >= 0.15))} | "
                f"{fmt(rate(records, COHORTS[1][1]))} | "
                f"{fmt(rate(records, COHORTS[2][1]))} |"
            )
    print()
    print("## Scale/Cap Summaries")
    print()
    gap_columns = " | ".join(
        f"Xi/R cap @ +{gap:g}b q50/q90/top" for gap in gap_bits
    )
    print(
        "| label | population | cohort | count | floor q50/q90/top | "
        "loss q50/q90/top | cand min bits q50/q90/top | "
        "profile slack bits q50/q90/top | top5 q50/q90/top | "
        f"N2 q50/q90/top | {gap_columns} |"
    )
    print(
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|"
        + "---:|" * len(gap_bits)
    )
    for result in results:
        for pop_name in ("raw", "root-min", "canonical"):
            records = population(result, pop_name)
            for cohort_label, predicate in COHORTS:
                selected = tuple(record for record in records if predicate(record))
                summary = summarize_records(selected, gap_bits=gap_bits)
                gap_text = " | ".join(fmt_triple(values) for values in summary.gap_bounds)
                print(
                    f"| {result.spec.label} | {pop_name} | {cohort_label} | "
                    f"{summary.count} | {fmt_triple(summary.floor)} | "
                    f"{fmt_triple(summary.loss)} | {fmt_triple(summary.candidate_min)} | "
                    f"{fmt_triple(summary.profile_slack)} | {fmt_triple(summary.top5)} | "
                    f"{fmt_triple(summary.low_count_2)} | {gap_text} |"
                )


def run_probe(
    *,
    row: tuple[int, int] | None,
    samples: int,
    matched_controls: int,
    root_visible_controls: bool,
    control_pilot_samples: int,
    control_min_root_hits: int,
    control_max_attempts: int,
    gap_bits: tuple[float, ...],
    seed: int,
    output: Path | None,
    progress_every: int,
) -> tuple[CylinderScaleCapRecords, ...]:
    """Run the cylinder-conditioned scale/cap replay."""
    rng = random.Random(seed)
    named = tuple(spec for spec in named_h6_specs() if row is None or spec.row == row)
    if not named:
        raise ValueError("no named H6 specs for row")
    specs = expand_specs(
        named,
        matched_controls=matched_controls,
        rng=rng,
        root_visible_controls=root_visible_controls,
        control_pilot_samples=control_pilot_samples,
        control_min_root_hits=control_min_root_hits,
        control_max_attempts=control_max_attempts,
    )
    contexts = {spec.row: row_context(spec.row) for spec in specs}
    results: list[CylinderScaleCapRecords] = []
    for index, spec in enumerate(specs, start=1):
        result = score_spec(
            spec,
            samples=samples,
            rng=rng,
            context=contexts[spec.row],
            gap_bits=gap_bits,
        )
        results.append(result)
        if progress_every > 0 and index % progress_every == 0:
            print(
                f"PROGRESS specs={index}/{len(specs)} "
                f"row={spec.row[0]},{spec.row[1]} profiles="
                f"{len(contexts[spec.row].profile_cap_cache)}",
                flush=True,
            )
    result_tuple = tuple(results)
    rows = tuple(sorted({spec.row for spec in specs}))
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(
                rows=rows,
                samples=samples,
                matched_controls=matched_controls,
                gap_bits=gap_bits,
                results=result_tuple,
            )
    else:
        print_report(
            rows=rows,
            samples=samples,
            matched_controls=matched_controls,
            gap_bits=gap_bits,
            results=result_tuple,
        )
    return result_tuple


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row)
    parser.add_argument("--samples", type=int, default=2000)
    parser.add_argument("--matched-controls", type=int, default=1)
    parser.add_argument("--root-visible-controls", action="store_true")
    parser.add_argument("--control-pilot-samples", type=int, default=500)
    parser.add_argument("--control-min-root-hits", type=int, default=1)
    parser.add_argument("--control-max-attempts", type=int, default=100)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--seed", type=int, default=20260607)
    parser.add_argument("--progress-every", type=int, default=1)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.matched_controls < 0:
        raise SystemExit("--matched-controls must be non-negative")
    if args.control_pilot_samples <= 0:
        raise SystemExit("--control-pilot-samples must be positive")
    if args.control_min_root_hits < 0:
        raise SystemExit("--control-min-root-hits must be non-negative")
    if args.control_max_attempts <= 0:
        raise SystemExit("--control-max-attempts must be positive")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be non-negative")
    run_probe(
        row=args.row,
        samples=args.samples,
        matched_controls=args.matched_controls,
        root_visible_controls=args.root_visible_controls,
        control_pilot_samples=args.control_pilot_samples,
        control_min_root_hits=args.control_min_root_hits,
        control_max_attempts=args.control_max_attempts,
        gap_bits=tuple(args.gap_bit or (4.0, 8.0)),
        seed=args.seed,
        output=args.output,
        progress_every=args.progress_every,
    )
    if args.output is not None:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
