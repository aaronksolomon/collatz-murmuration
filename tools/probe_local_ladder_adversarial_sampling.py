#!/usr/bin/env python3
"""Adversarial sampler for aperiodic local-ladder geometric dominance.

This probe samples gap necklaces across rows and keeps mixed zero-return cases.
It biases generation toward repeated-pattern perturbations and small
geometric-dominance margins, while streaming progress for detached runs.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import time
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_local_ladder_barrier_coords import audit_necklace  # noqa: E402
from tools.probe_local_ladder_chain_charging import balanced_canonical  # noqa: E402


@dataclass(frozen=True)
class SampleRecord:
    mode: str
    attempts: int
    u: int
    z: int
    g: tuple[int, ...]
    q: int
    r: int
    zero_returns: tuple[int, ...]
    geo_margin: float
    crude_active_margin: float
    exact_margin: float
    active_theta: float
    debt_w: float
    active_z: float
    active_y: float
    geo_poly_at_1: int
    geo_poly_derivative_at_1: int
    neutral_ratio: float
    n_negative_blocks: int
    min_sigma: float | None


def canonical_rotation(g: tuple[int, ...]) -> tuple[int, ...]:
    return min(tuple(g[index:] + g[:index]) for index in range(len(g)))


def positive_multiplier_min_z(u: int) -> int:
    return math.floor(u * (math.log2(3.0) - 1.0)) + 1


def random_composition(rng: random.Random, u: int, z: int) -> tuple[int, ...]:
    values = [0] * u
    for _ in range(z):
        values[rng.randrange(u)] += 1
    return tuple(values)


def perturb_one_unit(rng: random.Random, g: tuple[int, ...]) -> tuple[int, ...] | None:
    values = list(g)
    donors = [index for index, value in enumerate(values) if value > 0]
    if not donors:
        return None
    src = rng.choice(donors)
    dst = rng.randrange(len(values))
    for _ in range(8):
        if dst != src:
            break
        dst = rng.randrange(len(values))
    if dst == src:
        return None
    values[src] -= 1
    values[dst] += 1
    return tuple(values)


def choose_row(rng: random.Random, min_u: int, max_u: int, max_z_ratio: float) -> tuple[int, int]:
    u = rng.randint(min_u, max_u)
    min_z = positive_multiplier_min_z(u)
    max_z = max(min_z, int(max_z_ratio * u))
    return u, rng.randint(min_z, max_z)


def generate_random(rng: random.Random, min_u: int, max_u: int, max_z_ratio: float) -> tuple[int, ...]:
    u, z = choose_row(rng, min_u, max_u, max_z_ratio)
    return random_composition(rng, u, z)


def generate_balanced_perturb(rng: random.Random, min_u: int, max_u: int, max_z_ratio: float) -> tuple[int, ...]:
    u, z = choose_row(rng, min_u, max_u, max_z_ratio)
    base = balanced_canonical(u, z)
    perturbed = perturb_one_unit(rng, base)
    return base if perturbed is None else perturbed


def generate_repeat_perturb(rng: random.Random, min_u: int, max_u: int, max_z_ratio: float) -> tuple[int, ...]:
    max_period = max(2, min(24, max_u // 2))
    period = rng.randint(2, max_period)
    multiplier = rng.randint(max(2, math.ceil(min_u / period)), max(2, max_u // period))
    min_z_base = positive_multiplier_min_z(period)
    max_z_base = max(min_z_base, int(max_z_ratio * period))
    base = random_composition(rng, period, rng.randint(min_z_base, max_z_base))
    repeated = base * multiplier
    perturbed = perturb_one_unit(rng, repeated)
    return repeated if perturbed is None else perturbed


def generate_low_pattern_perturb(rng: random.Random, min_u: int, max_u: int, _max_z_ratio: float) -> tuple[int, ...]:
    period = rng.choice([2, 3, 4])
    multiplier = rng.randint(max(2, math.ceil(min_u / period)), max(2, max_u // period))
    patterns = {
        2: (0, 2),
        3: (0, 1, 2),
        4: (0, 1, 2, 1),
    }
    repeated = patterns[period] * multiplier
    perturbed = perturb_one_unit(rng, repeated)
    return repeated if perturbed is None else perturbed


GENERATORS = {
    "random": generate_random,
    "balanced_perturb": generate_balanced_perturb,
    "repeat_perturb": generate_repeat_perturb,
    "low_pattern_perturb": generate_low_pattern_perturb,
}


def choose_mode(rng: random.Random) -> str:
    return rng.choices(
        population=["repeat_perturb", "low_pattern_perturb", "balanced_perturb", "random"],
        weights=[40, 25, 25, 10],
        k=1,
    )[0]


def audit_sample(g: tuple[int, ...], mode: str, attempts: int) -> SampleRecord | None:
    audit = audit_necklace(g)
    if not audit.is_aperiodic:
        return None
    if audit.g == balanced_canonical(len(g), sum(g)):
        return None
    if len(audit.zero_returns) <= 2 or audit.n_positive_terms == 0:
        return None
    return SampleRecord(
        mode=mode,
        attempts=attempts,
        u=len(g),
        z=sum(g),
        g=g,
        q=audit.q,
        r=audit.r,
        zero_returns=audit.zero_returns,
        geo_margin=audit.geo_margin,
        crude_active_margin=audit.crude_active_margin,
        exact_margin=audit.margin,
        active_theta=audit.active_theta,
        debt_w=audit.debt_w,
        active_z=audit.active_z,
        active_y=audit.active_y,
        geo_poly_at_1=audit.geo_poly_at_1,
        geo_poly_derivative_at_1=audit.geo_poly_derivative_at_1,
        neutral_ratio=audit.neutral_ratio,
        n_negative_blocks=audit.n_negative_blocks,
        min_sigma=audit.min_sigma,
    )


def collect_samples(
    *,
    sample_count: int,
    seed: int,
    min_u: int,
    max_u: int,
    max_z_ratio: float,
    max_attempts_factor: int,
    progress_interval: int,
    heartbeat_seconds: float,
    output: TextIO | None,
) -> tuple[list[SampleRecord], int]:
    rng = random.Random(seed)
    records: list[SampleRecord] = []
    seen: set[tuple[int, ...]] = set()
    attempts = 0
    max_attempts = sample_count * max_attempts_factor
    start = time.monotonic()
    last = start
    while len(records) < sample_count and attempts < max_attempts:
        attempts += 1
        mode = choose_mode(rng)
        g = GENERATORS[mode](rng, min_u, max_u, max_z_ratio)
        canonical = canonical_rotation(g)
        if canonical in seen:
            continue
        seen.add(canonical)
        record = audit_sample(g, mode, attempts)
        if record is None:
            continue
        records.append(record)
        now = time.monotonic()
        if len(records) % progress_interval == 0 or now - last >= heartbeat_seconds:
            print(
                f"PROGRESS accepted={len(records)} attempts={attempts} "
                f"elapsed={now - start:.2f}s min_geo={min(r.geo_margin for r in records):.6g} "
                f"g1_neg={sum(1 for r in records if r.geo_poly_at_1 < 0)}",
                file=output,
                flush=True,
            )
            last = now
    return records, attempts


CSV_FIELDS = [
    "mode",
    "attempts",
    "u",
    "z",
    "g",
    "q",
    "r",
    "zero_returns",
    "geo_margin",
    "crude_active_margin",
    "exact_margin",
    "active_theta",
    "debt_W",
    "active_Z",
    "active_Y",
    "G_at_1",
    "G_derivative_at_1",
    "neutral_ratio",
    "n_negative_blocks",
    "min_sigma",
]


def write_csv(records: list[SampleRecord], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for record in records:
            writer.writerow(
                {
                    "mode": record.mode,
                    "attempts": record.attempts,
                    "u": record.u,
                    "z": record.z,
                    "g": json.dumps(record.g),
                    "q": record.q,
                    "r": record.r,
                    "zero_returns": json.dumps(record.zero_returns),
                    "geo_margin": f"{record.geo_margin:.17g}",
                    "crude_active_margin": f"{record.crude_active_margin:.17g}",
                    "exact_margin": f"{record.exact_margin:.17g}",
                    "active_theta": f"{record.active_theta:.17g}",
                    "debt_W": f"{record.debt_w:.17g}",
                    "active_Z": f"{record.active_z:.17g}",
                    "active_Y": f"{record.active_y:.17g}",
                    "G_at_1": record.geo_poly_at_1,
                    "G_derivative_at_1": record.geo_poly_derivative_at_1,
                    "neutral_ratio": f"{record.neutral_ratio:.17g}",
                    "n_negative_blocks": record.n_negative_blocks,
                    "min_sigma": "" if record.min_sigma is None else f"{record.min_sigma:.17g}",
                }
            )


def write_markdown(
    records: list[SampleRecord],
    path: Path,
    *,
    sample_count: int,
    attempts: int,
    seed: int,
    min_u: int,
    max_u: int,
    elapsed: float,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    worst_geo = min(records, key=lambda record: record.geo_margin) if records else None
    worst_crude = min(records, key=lambda record: record.crude_active_margin) if records else None
    worst_g1 = min(records, key=lambda record: record.geo_poly_at_1) if records else None
    by_mode = {mode: sum(1 for record in records if record.mode == mode) for mode in GENERATORS}
    lines = [
        "# Aperiodic Geometric-Dominance Sampling Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- requested accepted samples: `{sample_count}`",
        f"- accepted samples: `{len(records)}`",
        f"- attempts: `{attempts}`",
        f"- seed: `{seed}`",
        f"- u range: `{min_u}` to `{max_u}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        "",
        "## Summary",
        "",
        f"- geometric dominance failures: `{sum(1 for r in records if r.geo_margin <= 1e-10)}`",
        f"- crude active repayment failures: `{sum(1 for r in records if r.crude_active_margin <= 1e-10)}`",
        f"- exact margin failures: `{sum(1 for r in records if r.exact_margin <= 1e-10)}`",
        f"- cases with `G(1) <= 0`: `{sum(1 for r in records if r.geo_poly_at_1 <= 0)}`",
        f"- cases with `G(1) < 0`: `{sum(1 for r in records if r.geo_poly_at_1 < 0)}`",
        f"- cases with `G(1) = 0` and `G'(1) <= 0`: "
        f"`{sum(1 for r in records if r.geo_poly_at_1 == 0 and r.geo_poly_derivative_at_1 <= 0)}`",
        f"- mode counts: `{by_mode}`",
    ]
    if worst_geo:
        lines.extend(
            [
                "",
                "## Worst Geometric Margin",
                "",
                f"- row: `({worst_geo.u},{worst_geo.z})`",
                f"- mode: `{worst_geo.mode}`",
                f"- g: `{list(worst_geo.g)}`",
                f"- zero returns: `{list(worst_geo.zero_returns)}`",
                f"- geo margin: `{worst_geo.geo_margin:.17g}`",
                f"- crude margin: `{worst_geo.crude_active_margin:.17g}`",
                f"- exact margin: `{worst_geo.exact_margin:.17g}`",
                f"- `G(1)`: `{worst_geo.geo_poly_at_1}`",
                f"- `G'(1)`: `{worst_geo.geo_poly_derivative_at_1}`",
            ]
        )
    if worst_crude:
        lines.extend(
            [
                "",
                "## Worst Crude Margin",
                "",
                f"- row: `({worst_crude.u},{worst_crude.z})`",
                f"- mode: `{worst_crude.mode}`",
                f"- g: `{list(worst_crude.g)}`",
                f"- crude margin: `{worst_crude.crude_active_margin:.17g}`",
            ]
        )
    if worst_g1:
        lines.extend(
            [
                "",
                "## Worst G(1)",
                "",
                f"- row: `({worst_g1.u},{worst_g1.z})`",
                f"- mode: `{worst_g1.mode}`",
                f"- g: `{list(worst_g1.g)}`",
                f"- geo margin: `{worst_g1.geo_margin:.17g}`",
                f"- `G(1)`: `{worst_g1.geo_poly_at_1}`",
                f"- `G'(1)`: `{worst_g1.geo_poly_derivative_at_1}`",
            ]
        )
    path.write_text("\n".join(lines) + "\n")


def main() -> None:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description="Adversarial aperiodic geometric-dominance sampler")
    parser.add_argument("--samples", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=20260709)
    parser.add_argument("--min-u", type=int, default=4)
    parser.add_argument("--max-u", type=int, default=96)
    parser.add_argument("--max-z-ratio", type=float, default=2.0)
    parser.add_argument("--max-attempts-factor", type=int, default=300)
    parser.add_argument("--progress-interval", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/adversarial_geo_sampling_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/adversarial_geo_sampling_{today}.md"),
    )
    args = parser.parse_args()

    start = time.monotonic()
    print(
        f"Adversarial sampler: samples={args.samples} seed={args.seed} "
        f"u=[{args.min_u},{args.max_u}]",
        flush=True,
    )
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    records, attempts = collect_samples(
        sample_count=args.samples,
        seed=args.seed,
        min_u=args.min_u,
        max_u=args.max_u,
        max_z_ratio=args.max_z_ratio,
        max_attempts_factor=args.max_attempts_factor,
        progress_interval=args.progress_interval,
        heartbeat_seconds=args.heartbeat_seconds,
        output=None,
    )
    elapsed = time.monotonic() - start
    write_csv(records, args.output_csv)
    write_markdown(
        records,
        args.output_md,
        sample_count=args.samples,
        attempts=attempts,
        seed=args.seed,
        min_u=args.min_u,
        max_u=args.max_u,
        elapsed=elapsed,
    )
    print("=" * 72, flush=True)
    print(f"Accepted samples: {len(records)}", flush=True)
    print(f"Attempts:         {attempts}", flush=True)
    print(f"Elapsed seconds:  {elapsed:.3f}", flush=True)
    print(f"Wrote CSV:        {args.output_csv}", flush=True)
    print(f"Wrote markdown:   {args.output_md}", flush=True)


if __name__ == "__main__":
    main()
