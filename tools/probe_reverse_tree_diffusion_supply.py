"""Probe diffusion supply in positive reverse-tree prefixes."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.backward_tree_row_supply import ReverseState
from tools.exact_reverse_tree_scale_panel import exact_reverse_states
from tools.probe_floor_cokernel import sampled_fixed_row_words
from tools.probe_hercher_affine_pressure import HercherAffineRecord, record_for_word
from tools.probe_knight_near_frontier import percentile_leq


@dataclass(frozen=True)
class ReverseDiffusionRecord:
    """One reverse-tree prefix with word-diffusion rank fields."""

    state: ReverseState
    record: HercherAffineRecord
    baseline_count: int
    peer_count: int
    effective_percentile: float
    top_share_percentile: float
    local_load_percentile: float
    spread_percentile: float
    pressure_percentile: float
    peer_effective_percentile: float | None
    peer_top_share_percentile: float | None


def range_text(values: Iterable[float | int | None], *, digits: int = 3) -> str:
    """Return min/median/max text, skipping missing values."""
    ordered = sorted(float(value) for value in values if value is not None)
    if not ordered:
        return "-"
    return f"{ordered[0]:.{digits}f}/{median(ordered):.{digits}f}/{ordered[-1]:.{digits}f}"


def baseline_records(
    row: tuple[int, int],
    *,
    samples: int,
    seed: int,
) -> tuple[HercherAffineRecord, ...]:
    """Return sampled fixed-row diffusion records."""
    rng = random.Random(seed + row[0] * 1009 + row[1])
    length, odd_steps = row
    records = []
    seen = set()
    for word in sampled_fixed_row_words(length, odd_steps, samples=samples, rng=rng):
        try:
            record = record_for_word(word)
        except ValueError:
            continue
        if record.word in seen:
            continue
        seen.add(record.word)
        records.append(record)
    return tuple(records)


def rank_value(records: tuple[HercherAffineRecord, ...], field: str, value: float) -> float:
    """Return empirical percentile for one field."""
    return percentile_leq(tuple(sorted(float(getattr(item, field)) for item in records)), value)


def peer_records(
    baseline: tuple[HercherAffineRecord, ...],
    record: HercherAffineRecord,
    *,
    m_radius: int,
    run_radius: int,
) -> tuple[HercherAffineRecord, ...]:
    """Return row-baseline peers with comparable visible block profile."""
    return tuple(
        item
        for item in baseline
        if abs(item.local_minima - record.local_minima) <= m_radius
        and abs(item.max_one_run - record.max_one_run) <= run_radius
        and abs(item.max_zero_run - record.max_zero_run) <= run_radius
    )


def optional_rank(
    records: tuple[HercherAffineRecord, ...],
    field: str,
    value: float,
) -> float | None:
    """Return empirical percentile or None if no peers are available."""
    if not records:
        return None
    return rank_value(records, field, value)


def usable_state_record(state: ReverseState) -> HercherAffineRecord | None:
    """Return a diffusion record for a reverse state, or None if not scoreable."""
    if state.depth == 0 or state.odd_steps == 0 or state.odd_steps == state.depth:
        return None
    try:
        return record_for_word(state.word)
    except ValueError:
        return None


def rank_states(
    states: tuple[ReverseState, ...],
    *,
    samples: int,
    seed: int,
    m_radius: int,
    run_radius: int,
    min_depth: int,
) -> tuple[ReverseDiffusionRecord, ...]:
    """Rank reverse-tree states against fixed-row word baselines."""
    baseline_by_row: dict[tuple[int, int], tuple[HercherAffineRecord, ...]] = {}
    ranked = []
    for state in states:
        if state.depth < min_depth:
            continue
        record = usable_state_record(state)
        if record is None:
            continue
        row = (state.depth, state.odd_steps)
        baseline = baseline_by_row.setdefault(
            row,
            baseline_records(row, samples=samples, seed=seed),
        )
        if not baseline:
            continue
        peers = peer_records(
            baseline,
            record,
            m_radius=m_radius,
            run_radius=run_radius,
        )
        ranked.append(
            ReverseDiffusionRecord(
                state=state,
                record=record,
                baseline_count=len(baseline),
                peer_count=len(peers),
                effective_percentile=rank_value(
                    baseline,
                    "forcing_effective_ratio",
                    record.forcing_effective_ratio,
                ),
                top_share_percentile=rank_value(
                    baseline,
                    "forcing_top_share",
                    record.forcing_top_share,
                ),
                local_load_percentile=rank_value(
                    baseline,
                    "local_minimum_load",
                    record.local_minimum_load,
                ),
                spread_percentile=rank_value(
                    baseline,
                    "local_profile_spread",
                    record.local_profile_spread,
                ),
                pressure_percentile=rank_value(
                    baseline,
                    "additive_pressure",
                    record.additive_pressure,
                ),
                peer_effective_percentile=optional_rank(
                    peers,
                    "forcing_effective_ratio",
                    record.forcing_effective_ratio,
                ),
                peer_top_share_percentile=optional_rank(
                    peers,
                    "forcing_top_share",
                    record.forcing_top_share,
                ),
            )
        )
    return tuple(ranked)


def print_report(ranked: tuple[ReverseDiffusionRecord, ...], *, top: int) -> None:
    """Print a markdown reverse-tree diffusion supply report."""
    print("# Reverse-Tree Prefix Diffusion Supply Probe")
    print()
    print(
        "| row | states | baseline | peers | E/m pct | top pct | load pct | "
        "spread pct | pressure pct | peer E/m | peer top | Q bits | scale drift |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    grouped: dict[tuple[int, int], list[ReverseDiffusionRecord]] = {}
    for item in ranked:
        grouped.setdefault((item.state.depth, item.state.odd_steps), []).append(item)
    for row, items in sorted(grouped.items()):
        print(
            f"| ({row[0]},{row[1]}) | {len(items)} | "
            f"{range_text((item.baseline_count for item in items), digits=0)} | "
            f"{range_text((item.peer_count for item in items), digits=0)} | "
            f"{range_text((item.effective_percentile for item in items))} | "
            f"{range_text((item.top_share_percentile for item in items))} | "
            f"{range_text((item.local_load_percentile for item in items))} | "
            f"{range_text((item.spread_percentile for item in items))} | "
            f"{range_text((item.pressure_percentile for item in items))} | "
            f"{range_text((item.peer_effective_percentile for item in items))} | "
            f"{range_text((item.peer_top_share_percentile for item in items))} | "
            f"{range_text((item.state.return_bits for item in items))} | "
            f"{range_text((item.state.scale_drift_bits for item in items))} |"
        )

    if not ranked:
        return
    print()
    print("## Lowest-Diffusion Supplied Prefixes")
    print()
    print(
        "| rank | row | E/m | top | E/m pct | peer E/m | m | max runs | "
        "Q bits | scale drift | start | terminal | word |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---|")
    for index, item in enumerate(
        sorted(ranked, key=lambda item: item.record.forcing_effective_ratio)[:top],
        start=1,
    ):
        peer_effective = (
            "-"
            if item.peer_effective_percentile is None
            else f"{item.peer_effective_percentile:.3f}"
        )
        word = "".join(str(bit) for bit in item.state.word)
        print(
            f"| {index} | ({item.state.depth},{item.state.odd_steps}) | "
            f"{item.record.forcing_effective_ratio:.3f} | "
            f"{item.record.forcing_top_share:.3f} | "
            f"{item.effective_percentile:.3f} | {peer_effective} | "
            f"{item.record.local_minima} | "
            f"{item.record.max_one_run}/{item.record.max_zero_run} | "
            f"{item.state.return_bits:.3f} | {item.state.scale_drift_bits:.3f} | "
            f"{item.state.current} | {item.state.terminal} | `{word}` |"
        )


def main() -> None:
    """Run the reverse-tree prefix diffusion supply probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--terminal", action="append", type=int, required=True)
    parser.add_argument("--max-depth", type=int, default=18)
    parser.add_argument("--floor", type=int, default=1)
    parser.add_argument("--min-depth", type=int, default=8)
    parser.add_argument("--samples", type=int, default=400)
    parser.add_argument("--seed", type=int, default=20260602)
    parser.add_argument("--m-radius", type=int, default=1)
    parser.add_argument("--run-radius", type=int, default=1)
    parser.add_argument("--top", type=int, default=12)
    args = parser.parse_args()

    if args.max_depth < 0:
        raise SystemExit("--max-depth must be non-negative")
    if args.floor <= 0:
        raise SystemExit("--floor must be positive")
    if args.min_depth < 0:
        raise SystemExit("--min-depth must be non-negative")
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.m_radius < 0 or args.run_radius < 0:
        raise SystemExit("--m-radius and --run-radius must be non-negative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")

    states = exact_reverse_states(
        tuple(args.terminal),
        max_depth=args.max_depth,
        floor=args.floor,
    )
    ranked = rank_states(
        states,
        samples=args.samples,
        seed=args.seed,
        m_radius=args.m_radius,
        run_radius=args.run_radius,
        min_depth=args.min_depth,
    )
    print_report(ranked, top=args.top)


if __name__ == "__main__":
    main()
