"""Stream uniform fixed-row random-word floor and bridge distributions."""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import statistics
import sys
import time
from dataclasses import dataclass
from pathlib import Path

from collatz.bridge_analysis import LOG2_THREE, minimum_reciprocal_prefix_weight
from collatz.cycles import uniform_ab_parity_vector

RECORD_FIELDS = (
    "n",
    "u",
    "sample_index",
    "row_seed",
    "floor_ratio",
    "n_floor_ratio",
    "bridge_q_min",
    "bridge_q_max",
    "max_walk_roots",
    "max_bridge_height",
    "word_hex",
)

SUMMARY_FIELDS = (
    "n",
    "u",
    "samples",
    "seed",
    "row_seed",
    "dkw_alpha",
    "dkw_epsilon",
    "floor_mean",
    "floor_stdev",
    "floor_q10",
    "floor_q25",
    "floor_q50",
    "floor_q75",
    "floor_q90",
    "floor_q95",
    "floor_q99",
    "floor_max",
    "n_floor_q50",
    "n_floor_q90",
    "bridge_q_q50",
    "bridge_q_q90",
    "floor_bridge_q_correlation",
    "u_floor_over_q_q50",
    "u_floor_over_q_mean",
    "multi_max_root_fraction",
)


@dataclass(frozen=True)
class BridgeMetrics:
    """Root-plateau-invariant range of dyadic bridge statistics."""

    q_min: float
    q_max: float
    max_walk_roots: int
    max_height: int


def positive_denominator_odd_steps(n: int) -> int:
    """Return the largest odd-step count with ``2**n > 3**u``."""
    if n < 2:
        raise ValueError("row length must be at least 2")
    u = math.floor(n / LOG2_THREE)
    if not n // 2 <= u <= 2 * n // 3:
        raise ValueError(f"row ({n},{u}) is outside the AB strip")
    return u


def uniform_fixed_weight_word(n: int, u: int, rng: random.Random) -> tuple[int, ...]:
    """Draw one word uniformly from the fixed-weight row ``(n,u)``."""
    if not 0 <= u <= n:
        raise ValueError("odd-step count must lie between zero and n")
    positions = rng.sample(range(n), u)
    bits = [0] * n
    for position in positions:
        bits[position] = 1
    return tuple(bits)


def cyclic_zero_gaps(word: tuple[int, ...]) -> tuple[int, ...]:
    """Return zero counts after successive ones in cyclic order."""
    positions = [index for index, bit in enumerate(word) if bit]
    if not positions:
        raise ValueError("word must contain at least one odd step")
    n = len(word)
    return tuple(
        (positions[(index + 1) % len(positions)] - position - 1) % n for index, position in enumerate(positions)
    )


def _walk_heights(gaps: tuple[int, ...]) -> tuple[int, ...]:
    u = len(gaps)
    z = sum(gaps)
    prefix = 0
    heights = [0]
    for index in range(1, u):
        prefix += gaps[index - 1]
        heights.append(u * prefix - index * z)
    return tuple(heights)


def _bridge_for_root(gaps: tuple[int, ...], root: int) -> tuple[int, ...]:
    rooted = gaps[root:] + gaps[:root]
    u = len(rooted)
    z = sum(rooted)
    prefix = 0
    bridge = [0]
    for phase, gap in enumerate(rooted, start=1):
        prefix += gap
        bridge.append((phase * z) // u - prefix)
    if any(height < 0 for height in bridge):
        raise ArithmeticError("maximum-walk root produced a negative bridge")
    return tuple(bridge)


def bridge_metrics(word: tuple[int, ...]) -> BridgeMetrics:
    """Return dyadic bridge mass over every maximum-walk root."""
    gaps = cyclic_zero_gaps(word)
    heights = _walk_heights(gaps)
    maximum = max(heights)
    roots = tuple(index for index, height in enumerate(heights) if height == maximum)
    bridges = tuple(_bridge_for_root(gaps, root) for root in roots)
    q_values = tuple(sum(math.ldexp(1.0, -height) for height in bridge[:-1]) for bridge in bridges)
    return BridgeMetrics(
        q_min=min(q_values),
        q_max=max(q_values),
        max_walk_roots=len(roots),
        max_height=max(max(bridge) for bridge in bridges),
    )


def quantile(values: list[float], probability: float) -> float:
    """Return a linearly interpolated empirical quantile."""
    if not values:
        raise ValueError("quantile requires at least one value")
    ordered = sorted(values)
    location = probability * (len(ordered) - 1)
    lower = math.floor(location)
    upper = math.ceil(location)
    if lower == upper:
        return ordered[lower]
    weight = location - lower
    return ordered[lower] * (1.0 - weight) + ordered[upper] * weight


def pearson_correlation(left: list[float], right: list[float]) -> float:
    """Return the population Pearson correlation of paired observations."""
    if len(left) != len(right) or len(left) < 2:
        raise ValueError("correlation requires equally sized nontrivial samples")
    left_mean = statistics.fmean(left)
    right_mean = statistics.fmean(right)
    covariance = statistics.fmean((x - left_mean) * (y - right_mean) for x, y in zip(left, right, strict=True))
    return covariance / (statistics.pstdev(left) * statistics.pstdev(right))


def word_hex(word: tuple[int, ...]) -> str:
    """Encode a word with position zero as the least-significant bit."""
    value = sum(bit << index for index, bit in enumerate(word))
    width = (len(word) + 3) // 4
    return f"{value:0{width}x}"


def _write_progress(
    path: Path,
    *,
    n: int,
    u: int,
    completed: int,
    samples: int,
    seed: int,
    row_seed: int,
    floor_values: list[float],
    q_values: list[float],
    started: float,
) -> None:
    payload = {
        "status": "running",
        "n": n,
        "u": u,
        "completed": completed,
        "samples": samples,
        "seed": seed,
        "row_seed": row_seed,
        "elapsed_seconds": time.monotonic() - started,
        "floor_max": max(floor_values),
        "floor_mean": statistics.fmean(floor_values),
        "bridge_q_mean": statistics.fmean(q_values),
    }
    path.write_text(json.dumps(payload, indent=2) + "\n")


def run_probe(args: argparse.Namespace) -> None:
    """Run the streaming distribution probe."""
    records_path = Path(args.output_records)
    summary_path = Path(args.output_summary)
    progress_path = Path(args.progress)
    for path in (records_path, summary_path, progress_path):
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and not args.overwrite:
            raise FileExistsError(f"refusing to overwrite existing output: {path}")

    started = time.monotonic()
    with records_path.open("w", newline="") as records_handle, summary_path.open("w", newline="") as summary_handle:
        records_writer = csv.DictWriter(records_handle, fieldnames=RECORD_FIELDS)
        summary_writer = csv.DictWriter(summary_handle, fieldnames=SUMMARY_FIELDS)
        records_writer.writeheader()
        summary_writer.writeheader()
        records_handle.flush()
        summary_handle.flush()

        for n in args.lengths:
            u = positive_denominator_odd_steps(n)
            row_seed = args.seed ^ (n << 32) ^ u
            rng = random.Random(row_seed)
            ab_word = uniform_ab_parity_vector(n, u)
            ab_floor = minimum_reciprocal_prefix_weight(ab_word)
            floors: list[float] = []
            q_values: list[float] = []
            multi_roots = 0

            for sample_index in range(args.samples):
                word = uniform_fixed_weight_word(n, u, rng)
                floor_ratio = minimum_reciprocal_prefix_weight(word) / ab_floor
                metrics = bridge_metrics(word)
                floors.append(floor_ratio)
                q_values.append(metrics.q_min)
                multi_roots += metrics.max_walk_roots > 1
                records_writer.writerow(
                    {
                        "n": n,
                        "u": u,
                        "sample_index": sample_index,
                        "row_seed": row_seed,
                        "floor_ratio": f"{floor_ratio:.17g}",
                        "n_floor_ratio": f"{n * floor_ratio:.17g}",
                        "bridge_q_min": f"{metrics.q_min:.17g}",
                        "bridge_q_max": f"{metrics.q_max:.17g}",
                        "max_walk_roots": metrics.max_walk_roots,
                        "max_bridge_height": metrics.max_height,
                        "word_hex": word_hex(word),
                    }
                )
                completed = sample_index + 1
                if completed % args.flush_every == 0 or completed == args.samples:
                    records_handle.flush()
                    _write_progress(
                        progress_path,
                        n=n,
                        u=u,
                        completed=completed,
                        samples=args.samples,
                        seed=args.seed,
                        row_seed=row_seed,
                        floor_values=floors,
                        q_values=q_values,
                        started=started,
                    )
                    print(
                        f"[progress] row=({n},{u}) samples={completed}/{args.samples} "
                        f"floor_mean={statistics.fmean(floors):.6g} "
                        f"floor_max={max(floors):.6g} elapsed={time.monotonic() - started:.1f}s",
                        flush=True,
                    )

            dkw_epsilon = math.sqrt(math.log(2.0 / args.dkw_alpha) / (2.0 * args.samples))
            scaled_mass_ratios = [
                u * floor_ratio / q_value for floor_ratio, q_value in zip(floors, q_values, strict=True)
            ]
            summary_writer.writerow(
                {
                    "n": n,
                    "u": u,
                    "samples": args.samples,
                    "seed": args.seed,
                    "row_seed": row_seed,
                    "dkw_alpha": args.dkw_alpha,
                    "dkw_epsilon": f"{dkw_epsilon:.17g}",
                    "floor_mean": f"{statistics.fmean(floors):.17g}",
                    "floor_stdev": f"{statistics.stdev(floors):.17g}",
                    "floor_q10": f"{quantile(floors, 0.10):.17g}",
                    "floor_q25": f"{quantile(floors, 0.25):.17g}",
                    "floor_q50": f"{quantile(floors, 0.50):.17g}",
                    "floor_q75": f"{quantile(floors, 0.75):.17g}",
                    "floor_q90": f"{quantile(floors, 0.90):.17g}",
                    "floor_q95": f"{quantile(floors, 0.95):.17g}",
                    "floor_q99": f"{quantile(floors, 0.99):.17g}",
                    "floor_max": f"{max(floors):.17g}",
                    "n_floor_q50": f"{n * quantile(floors, 0.50):.17g}",
                    "n_floor_q90": f"{n * quantile(floors, 0.90):.17g}",
                    "bridge_q_q50": f"{quantile(q_values, 0.50):.17g}",
                    "bridge_q_q90": f"{quantile(q_values, 0.90):.17g}",
                    "floor_bridge_q_correlation": f"{pearson_correlation(floors, q_values):.17g}",
                    "u_floor_over_q_q50": f"{quantile(scaled_mass_ratios, 0.50):.17g}",
                    "u_floor_over_q_mean": f"{statistics.fmean(scaled_mass_ratios):.17g}",
                    "multi_max_root_fraction": f"{multi_roots / args.samples:.17g}",
                }
            )
            summary_handle.flush()

    progress_path.write_text(
        json.dumps(
            {
                "status": "complete",
                "lengths": args.lengths,
                "samples_per_row": args.samples,
                "seed": args.seed,
                "elapsed_seconds": time.monotonic() - started,
                "records": str(records_path),
                "summary": str(summary_path),
            },
            indent=2,
        )
        + "\n"
    )
    print(f"[complete] summary={summary_path} records={records_path}", flush=True)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--length", dest="lengths", type=int, action="append")
    parser.add_argument("--samples", type=int, default=10_000)
    parser.add_argument("--seed", type=int, default=2026071601)
    parser.add_argument("--dkw-alpha", type=float, default=0.01)
    parser.add_argument("--flush-every", type=int, default=250)
    parser.add_argument(
        "--output-records",
        default="working_data/average_word_floor/random_word_floor_records_20260716.csv",
    )
    parser.add_argument(
        "--output-summary",
        default="working_data/average_word_floor/random_word_floor_summary_20260716.csv",
    )
    parser.add_argument(
        "--progress",
        default="working_data/average_word_floor/random_word_floor_progress_20260716.json",
    )
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args(argv)
    args.lengths = args.lengths or [65, 149, 233, 317, 401, 485, 1024]
    if args.samples < 2:
        parser.error("--samples must be at least 2")
    if args.flush_every < 1:
        parser.error("--flush-every must be positive")
    if not 0 < args.dkw_alpha < 1:
        parser.error("--dkw-alpha must lie strictly between zero and one")
    return args


def main() -> None:
    try:
        run_probe(parse_args())
    except KeyboardInterrupt:
        print("[stopped] partial records and progress checkpoint retained", file=sys.stderr, flush=True)
        raise


if __name__ == "__main__":
    main()
