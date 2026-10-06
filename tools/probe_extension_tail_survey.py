"""Extension-tail survey: Lemma E test.

For each named high-lift H6 cylinder, score symbolic completion tail rates
across three arms:

  named   - the actual high-lift cylinder from the H6 lift reports
  matched - same incoming/outgoing ones counts, random bits
  random  - cylinder drawn from the fixed-row symbolic distribution

Rates measured: loss<=2, 2.5, 3, 3.5 and floor>=0.10, 0.15, 0.20.

If high-lift (named) cylinders have a *worse* low-loss tail than matched and
random controls, that is direct empirical support for Lemma E.  If not, the
cylinder concentration is interesting but not useful for a cycle-bound.

PROGRESS {completed}/{total} is emitted every --progress-interval completions
and unconditionally at the end of every arm.  Per-arm result rows stream to
stdout as each arm finishes so the job log is useful even if interrupted.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from dataclasses import dataclass

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_cylinder_extension_tail import (
    CylinderSpec,
    named_h6_specs,
    random_completion,
    random_matched_spec,
)
from tools.probe_symbolic_floor_structure import random_fixed_row_word
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word, rotate
from tools.survey_integer_near_cycles import parse_row

_ARM_NAMED = "named"
_ARM_MATCHED = "matched"
_ARM_RANDOM = "random"


@dataclass(frozen=True)
class SurveyArm:
    """One arm of the extension tail survey."""

    arm_type: str
    index: int
    parent_label: str
    spec: CylinderSpec


@dataclass(frozen=True)
class SurveyStats:
    """Tail-rate summary for one scored arm."""

    arm: SurveyArm
    samples: int
    root_min_rate: float
    canonical_rate: float
    loss2_rate: float
    loss25_rate: float
    loss3_rate: float
    loss35_rate: float
    floor10_rate: float
    floor15_rate: float
    floor20_rate: float
    loss3_floor15_rate: float


@dataclass
class SurveyCounts:
    """Mutable counters used while scoring one survey arm."""

    root_min: int = 0
    canonical: int = 0
    loss2: int = 0
    loss25: int = 0
    loss3: int = 0
    loss35: int = 0
    floor10: int = 0
    floor15: int = 0
    floor20: int = 0
    loss3_floor15: int = 0

    def update(
        self,
        *,
        is_root_min: bool,
        is_canonical: bool,
        weighted_loss_bits: float,
        floor_ratio: float,
    ) -> None:
        """Update counters from one sampled completion."""
        self.root_min += int(is_root_min)
        self.canonical += int(is_canonical)
        self.loss2 += int(weighted_loss_bits <= 2.0)
        self.loss25 += int(weighted_loss_bits <= 2.5)
        self.loss3 += int(weighted_loss_bits <= 3.0)
        self.loss35 += int(weighted_loss_bits <= 3.5)
        self.floor10 += int(floor_ratio >= 0.10)
        self.floor15 += int(floor_ratio >= 0.15)
        self.floor20 += int(floor_ratio >= 0.20)
        self.loss3_floor15 += int(weighted_loss_bits <= 3.0 and floor_ratio >= 0.15)


def random_symbolic_spec(
    row: tuple[int, int],
    *,
    incoming_depth: int,
    outgoing_depth: int,
    rng: random.Random,
    label: str,
) -> CylinderSpec:
    """Return a random cylinder sampled from the fixed-row symbolic distribution.

    Samples a uniform fixed-row word, rotates to its Haar/weighted minimum,
    then extracts the incoming and outgoing blocks at the given depths.
    """
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    word = random_fixed_row_word(row, rng)
    profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    rooted = rotate(word, profile.minimum_root)
    return CylinderSpec(
        label=label,
        row=row,
        incoming=rooted[-incoming_depth:],
        outgoing=rooted[:outgoing_depth],
    )


def score_arm(
    arm: SurveyArm,
    *,
    samples: int,
    rng: random.Random,
    global_offset: int,
    global_total: int,
    progress_interval: int,
) -> SurveyStats:
    """Score one arm with streaming PROGRESS output.

    PROGRESS is emitted every progress_interval completions and unconditionally
    at arm completion so the job queue always has a current marker.
    """
    spec = arm.spec
    ab_word = uniform_ab_parity_vector(*spec.row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    counts = SurveyCounts()
    for i in range(samples):
        word = random_completion(spec, rng=rng)
        profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
        rooted = rotate(word, profile.minimum_root)
        is_root_min = profile.minimum_root == 0
        is_canonical = (
            rooted[: len(spec.outgoing)] == spec.outgoing
            and rooted[-len(spec.incoming) :] == spec.incoming
        )
        floor_ratio = minimum_reciprocal_prefix_weight(word) / ab_weight
        counts.update(
            is_root_min=is_root_min,
            is_canonical=is_canonical,
            weighted_loss_bits=profile.weighted_loss_bits,
            floor_ratio=floor_ratio,
        )
        completed = global_offset + i + 1
        if completed % progress_interval == 0:
            print(f"PROGRESS {completed}/{global_total}", flush=True)

    arm_end = global_offset + samples
    if arm_end % progress_interval != 0:
        print(f"PROGRESS {arm_end}/{global_total}", flush=True)

    return SurveyStats(
        arm=arm,
        samples=samples,
        root_min_rate=counts.root_min / samples,
        canonical_rate=counts.canonical / samples,
        loss2_rate=counts.loss2 / samples,
        loss25_rate=counts.loss25 / samples,
        loss3_rate=counts.loss3 / samples,
        loss35_rate=counts.loss35 / samples,
        floor10_rate=counts.floor10 / samples,
        floor15_rate=counts.floor15 / samples,
        floor20_rate=counts.floor20 / samples,
        loss3_floor15_rate=counts.loss3_floor15 / samples,
    )


def build_arms(
    named_specs: tuple[CylinderSpec, ...],
    *,
    matched_controls: int,
    random_baselines: int,
    incoming_depth: int,
    outgoing_depth: int,
    rng: random.Random,
) -> tuple[SurveyArm, ...]:
    """Return all arms in named-grouped order."""
    arms: list[SurveyArm] = []
    for spec in named_specs:
        arms.append(SurveyArm(_ARM_NAMED, 0, spec.label, spec))
        for k in range(matched_controls):
            control = random_matched_spec(spec, rng=rng, label=f"{spec.label} matched-{k + 1}")
            arms.append(SurveyArm(_ARM_MATCHED, k + 1, spec.label, control))
        for k in range(random_baselines):
            baseline = random_symbolic_spec(
                spec.row,
                incoming_depth=incoming_depth,
                outgoing_depth=outgoing_depth,
                rng=rng,
                label=f"{spec.label} random-{k + 1}",
            )
            arms.append(SurveyArm(_ARM_RANDOM, k + 1, spec.label, baseline))
    return tuple(arms)


_HEADER = (
    "| parent-spec | arm | row | incoming | outgoing | n | "
    "root=min | canonical | loss<=2 | loss<=2.5 | loss<=3 | loss<=3.5 | "
    "floor>=0.10 | floor>=0.15 | floor>=0.20 | loss3&floor15 |"
)
_DIVIDER = "|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"


def _arm_label(arm: SurveyArm) -> str:
    if arm.arm_type == _ARM_NAMED:
        return "named"
    return f"{arm.arm_type}-{arm.index}"


def _bits(word: tuple[int, ...]) -> str:
    return "".join(str(b) for b in word)


def format_stat_row(stat: SurveyStats) -> str:
    """Return one markdown table row for a scored arm."""
    spec = stat.arm.spec
    return (
        f"| {stat.arm.parent_label} | {_arm_label(stat.arm)} | {spec.row} | "
        f"`{_bits(spec.incoming)}` | `{_bits(spec.outgoing)}` | {stat.samples} | "
        f"{stat.root_min_rate:.4f} | {stat.canonical_rate:.4f} | "
        f"{stat.loss2_rate:.4f} | {stat.loss25_rate:.4f} | "
        f"{stat.loss3_rate:.4f} | {stat.loss35_rate:.4f} | "
        f"{stat.floor10_rate:.4f} | {stat.floor15_rate:.4f} | "
        f"{stat.floor20_rate:.4f} | {stat.loss3_floor15_rate:.4f} |"
    )


def run_survey(
    arms: tuple[SurveyArm, ...],
    *,
    samples: int,
    rng: random.Random,
    progress_interval: int,
    output: Path | None,
) -> tuple[SurveyStats, ...]:
    """Score all arms, streaming per-arm rows to stdout as they complete."""
    total_samples = len(arms) * samples
    all_stats: list[SurveyStats] = []
    rows: list[str] = []

    print("# Extension Tail Survey — Lemma E Test")
    print()
    print(_HEADER)
    print(_DIVIDER)

    for arm_index, arm in enumerate(arms):
        stat = score_arm(
            arm,
            samples=samples,
            rng=rng,
            global_offset=arm_index * samples,
            global_total=total_samples,
            progress_interval=progress_interval,
        )
        all_stats.append(stat)
        row = format_stat_row(stat)
        print(row, flush=True)
        rows.append(row)

    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", encoding="utf-8") as handle:
            handle.write("# Extension Tail Survey — Lemma E Test\n\n")
            handle.write(_HEADER + "\n")
            handle.write(_DIVIDER + "\n")
            for row in rows:
                handle.write(row + "\n")
        print(f"wrote report: {output}", flush=True)

    return tuple(all_stats)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row)
    parser.add_argument("--samples", type=int, default=2000)
    parser.add_argument("--matched-controls", type=int, default=2)
    parser.add_argument("--random-baselines", type=int, default=2)
    parser.add_argument("--incoming-depth", type=int, default=6)
    parser.add_argument("--outgoing-depth", type=int, default=10)
    parser.add_argument("--progress-interval", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=20260608)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.matched_controls < 0:
        raise SystemExit("--matched-controls must be non-negative")
    if args.random_baselines < 0:
        raise SystemExit("--random-baselines must be non-negative")
    if args.incoming_depth <= 0 or args.outgoing_depth <= 0:
        raise SystemExit("--incoming-depth and --outgoing-depth must be positive")
    if args.progress_interval <= 0:
        raise SystemExit("--progress-interval must be positive")

    rng = random.Random(args.seed)
    named = tuple(s for s in named_h6_specs() if args.row is None or s.row == args.row)
    if not named:
        raise SystemExit(f"no named specs for row {args.row}")

    arms = build_arms(
        named,
        matched_controls=args.matched_controls,
        random_baselines=args.random_baselines,
        incoming_depth=args.incoming_depth,
        outgoing_depth=args.outgoing_depth,
        rng=rng,
    )

    run_survey(
        arms,
        samples=args.samples,
        rng=rng,
        progress_interval=args.progress_interval,
        output=args.output,
    )


if __name__ == "__main__":
    main()
