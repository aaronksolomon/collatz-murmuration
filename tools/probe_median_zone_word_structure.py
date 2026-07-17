#!/usr/bin/env python3
"""Extract and characterize row-relative median-zone Collatz words."""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from collatz.bridge_analysis import cyclic_zero_gaps

FEATURE_FIELDS = (
    "n",
    "u",
    "sample_index",
    "zone_rank",
    "plot_rank",
    "floor_ratio",
    "n_floor_ratio",
    "row_median_floor_ratio",
    "zone_q_low",
    "zone_q_high",
    "bridge_q2",
    "bridge_q_mean",
    "bridge_q_effective_support",
    "bridge_max_height",
    "bridge_mean_height",
    "bridge_area",
    "bridge_zero_contacts",
    "bridge_below_2",
    "bridge_below_4",
    "bridge_below_log2u",
    "bridge_level_intervals",
    "one_run_count",
    "max_one_run",
    "max_zero_run",
    "transition_density",
    "gap_walk_range",
    "bit_autocorr_1",
    "bit_autocorr_2",
    "bit_autocorr_4",
    "bit_autocorr_8",
    "green_root_mixture",
    "green_floor_ratio",
    "green_weight_bias",
    "green_response_mean_fraction",
    "green_response_max_fraction",
    "green_pi_effective_support",
    "canonical_word_hex",
)

PROFILE_FIELDS = (
    "n",
    "u",
    "plot_rank",
    "sample_index",
    "phase",
    "bit",
    "bridge_phase",
    "bridge_height",
    "dyadic_height_weight",
    "green_pi_root",
    "green_forcing",
    "green_response_fraction",
)

SUMMARY_FIELDS = (
    "n",
    "u",
    "source_samples",
    "zone_samples",
    "plot_samples",
    "zone_probability_low",
    "zone_probability_high",
    "floor_ratio_q_low",
    "floor_ratio_median",
    "floor_ratio_q_high",
    "n_floor_ratio_mean",
    "bridge_q2_mean",
    "bridge_q2_stdev",
    "green_weight_bias_mean",
    "one_run_count_mean",
    "bridge_max_height_mean",
    "corr_n_floor_q2",
    "corr_n_floor_run_count",
    "corr_n_floor_max_height",
    "corr_n_floor_green_root_mixture",
)

LEVEL_SUMMARY_FIELDS = (
    "n",
    "u",
    "zone_samples",
    "height",
    "n_h_mean",
    "n_h_q10",
    "n_h_q50",
    "n_h_q90",
    "weighted_mean_contribution",
    "remaining_tail_bound",
)


@dataclass(frozen=True)
class CanonicalWord:
    """A deterministic maximum-walk bridge orientation of one necklace."""

    bits: tuple[int, ...]
    gaps: tuple[int, ...]
    bridge: tuple[int, ...]
    q2: float


@dataclass(frozen=True)
class GreenProfile:
    """Floating Green data in the exact fixed mechanical gauge."""

    alpha: tuple[float, ...]
    response: tuple[float, ...]
    gauged: tuple[float, ...]
    pi_root: tuple[float, ...]
    q_values: tuple[float, ...]


def decode_word_hex(encoded: str, length: int) -> tuple[int, ...]:
    """Decode the baseline probe's least-significant-bit-first word format."""
    value = int(encoded, 16)
    if value.bit_length() > length:
        raise ValueError("encoded word exceeds declared length")
    return tuple((value >> index) & 1 for index in range(length))


def encode_word_hex(bits: tuple[int, ...]) -> str:
    """Encode a word with position zero as the least-significant bit."""
    value = sum(bit << index for index, bit in enumerate(bits))
    return f"{value:0{(len(bits) + 3) // 4}x}"


def _walk_heights(gaps: tuple[int, ...]) -> tuple[int, ...]:
    odd_steps = len(gaps)
    zero_steps = sum(gaps)
    prefix = 0
    values = [0]
    for phase in range(1, odd_steps):
        prefix += gaps[phase - 1]
        values.append(odd_steps * prefix - phase * zero_steps)
    return tuple(values)


def _bridge_for_root(gaps: tuple[int, ...], root: int) -> tuple[int, ...]:
    rooted = gaps[root:] + gaps[:root]
    odd_steps = len(rooted)
    zero_steps = sum(rooted)
    prefix = 0
    bridge = [0]
    for phase, gap in enumerate(rooted, start=1):
        prefix += gap
        bridge.append((phase * zero_steps) // odd_steps - prefix)
    if any(height < 0 for height in bridge):
        raise ArithmeticError("maximum-walk root produced a negative bridge")
    return tuple(bridge)


def _bits_from_gaps(gaps: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(bit for gap in gaps for bit in (1, *(0 for _ in range(gap))))


def _rho_profile_gap(gaps: tuple[int, ...]) -> tuple[int, ...]:
    """Return exact rooted translation numerators in cyclic gap order."""
    odd_steps = len(gaps)
    zero_steps = sum(gaps)
    denominator = 2 ** (odd_steps + zero_steps) - 3**odd_steps
    term = 3 ** (odd_steps - 1)
    first = term
    for phase in range(1, odd_steps):
        term = (term // 3) * 2 ** (gaps[phase - 1] + 1)
        first += term
    profile = [first]
    current = first
    for phase in range(odd_steps - 1):
        current, remainder = divmod(3 * current + denominator, 2 ** (gaps[phase] + 1))
        if remainder:
            raise ArithmeticError("rooted translation-numerator recurrence did not divide")
        profile.append(current)
    return tuple(profile)


def canonical_word(word: tuple[int, ...]) -> CanonicalWord:
    """Return the canonical maximum-walk AB-floor rooting of one word."""
    gaps = cyclic_zero_gaps(word)
    heights = _walk_heights(gaps)
    maximum = max(heights)
    rho_profile = _rho_profile_gap(gaps)
    candidates = []
    for root, height in enumerate(heights):
        if height != maximum:
            continue
        bridge = _bridge_for_root(gaps, root)
        q2 = sum(math.ldexp(1.0, -value) for value in bridge[:-1])
        rooted_gaps = gaps[root:] + gaps[:root]
        candidates.append((rho_profile[root], rooted_gaps, root, q2, bridge))
    _, rooted_gaps, _, q2, bridge = min(candidates)
    return CanonicalWord(
        bits=_bits_from_gaps(rooted_gaps),
        gaps=rooted_gaps,
        bridge=bridge,
        q2=q2,
    )


def _cyclic_affine_solution(mechanical: tuple[int, ...], source: tuple[float, ...]) -> tuple[float, ...]:
    multiplier = 1.0
    offset = 0.0
    for gap, value in zip(mechanical, source, strict=True):
        scale = float(2 ** (gap + 1))
        multiplier *= 3.0 / scale
        offset = (3.0 * offset + value) / scale
    if not 0.0 < multiplier < 1.0:
        raise ValueError("Green monodromy must be contractive")
    current = offset / (1.0 - multiplier)
    profile = []
    for gap, value in zip(mechanical, source, strict=True):
        profile.append(current)
        current = (3.0 * current + value) / float(2 ** (gap + 1))
    return tuple(profile)


def green_profile(bridge: tuple[int, ...], zero_steps: int) -> GreenProfile:
    """Evaluate the mechanical Green gauge for one legal bridge."""
    odd_steps = len(bridge) - 1
    mechanical = tuple(
        ((phase + 1) * zero_steps) // odd_steps - (phase * zero_steps) // odd_steps for phase in range(odd_steps)
    )
    q_values = tuple(math.ldexp(1.0, -height) for height in bridge[:-1])
    forcing = tuple(1.0 - value for value in q_values)
    alpha = _cyclic_affine_solution(mechanical, (1.0,) * odd_steps)
    response = _cyclic_affine_solution(mechanical, forcing)
    gauged = _cyclic_affine_solution(mechanical, q_values)
    if max(abs(left - right - third) for left, right, third in zip(alpha, response, gauged, strict=True)) > 1e-9:
        raise ArithmeticError("Green superposition failed")

    log_weights = tuple(
        (phase + (phase * zero_steps) // odd_steps) * math.log(2.0) + (odd_steps - 1 - phase) * math.log(3.0)
        for phase in range(odd_steps)
    )
    peak = max(log_weights)
    raw_weights = tuple(math.exp(value - peak) for value in log_weights)
    total = sum(raw_weights)
    pi_root = tuple(value / total for value in raw_weights)
    return GreenProfile(alpha=alpha, response=response, gauged=gauged, pi_root=pi_root, q_values=q_values)


def _run_lengths(bits: tuple[int, ...], target: int) -> tuple[int, ...]:
    if all(bit == target for bit in bits):
        return (len(bits),)
    start = next(index for index, bit in enumerate(bits) if bit != target)
    rotated = bits[start:] + bits[:start]
    runs = []
    current = 0
    for bit in rotated:
        if bit == target:
            current += 1
        elif current:
            runs.append(current)
            current = 0
    if current:
        runs.append(current)
    return tuple(runs)


def _cyclic_autocorrelation(bits: tuple[int, ...], lag: int) -> float:
    values = tuple(1.0 if bit else -1.0 for bit in bits)
    mean = statistics.fmean(values)
    variance = statistics.fmean((value - mean) ** 2 for value in values)
    if variance == 0.0:
        return 1.0
    return (
        statistics.fmean(
            (value - mean) * (values[(index + lag) % len(values)] - mean) for index, value in enumerate(values)
        )
        / variance
    )


def _level_interval_count(bridge: tuple[int, ...]) -> int:
    heights = bridge[:-1]
    intervals = 0
    for level in range(1, max(heights, default=0) + 1):
        active = tuple(height >= level for height in heights)
        intervals += sum(flag and not active[index - 1] for index, flag in enumerate(active))
    return intervals


def _gap_walk_range(gaps: tuple[int, ...]) -> int:
    heights = _walk_heights(gaps)
    return max(heights) - min(heights)


def _pearson(left: list[float], right: list[float]) -> float:
    if len(left) < 2 or statistics.pstdev(left) == 0.0 or statistics.pstdev(right) == 0.0:
        return math.nan
    left_mean = statistics.fmean(left)
    right_mean = statistics.fmean(right)
    covariance = statistics.fmean((x - left_mean) * (y - right_mean) for x, y in zip(left, right, strict=True))
    return covariance / (statistics.pstdev(left) * statistics.pstdev(right))


def _quantile(values: list[float], probability: float) -> float:
    ordered = sorted(values)
    location = probability * (len(ordered) - 1)
    lower = math.floor(location)
    upper = math.ceil(location)
    if lower == upper:
        return ordered[lower]
    weight = location - lower
    return ordered[lower] * (1.0 - weight) + ordered[upper] * weight


def _evenly_spaced_indices(size: int, count: int) -> set[int]:
    if count >= size:
        return set(range(size))
    if count <= 1:
        return {size // 2}
    return {round(index * (size - 1) / (count - 1)) for index in range(count)}


def _feature_row(
    source: dict[str, str],
    *,
    zone_rank: int,
    plot_rank: int | None,
    row_median: float,
    zone_low: float,
    zone_high: float,
) -> tuple[dict[str, object], CanonicalWord, GreenProfile]:
    n = int(source["n"])
    u = int(source["u"])
    word = decode_word_hex(source["word_hex"], n)
    canonical = canonical_word(word)
    if abs(canonical.q2 - float(source["bridge_q_min"])) > 1e-10:
        raise ArithmeticError("reconstructed bridge mass disagrees with baseline")
    green = green_profile(canonical.bridge, n - u)
    heights = canonical.bridge[:-1]
    q_values = green.q_values
    alpha_floor = min(green.alpha)
    actual = tuple(math.ldexp(value, height) for value, height in zip(green.gauged, heights, strict=True))
    green_floor_ratio = min(actual) / alpha_floor
    recorded_floor_ratio = float(source["floor_ratio"])
    if abs(green_floor_ratio - recorded_floor_ratio) > 2e-10:
        raise ArithmeticError("Green reconstruction disagrees with recorded floor")

    one_runs = _run_lengths(canonical.bits, 1)
    zero_runs = _run_lengths(canonical.bits, 0)
    pi_effective = 1.0 / sum(value * value for value in green.pi_root)
    q_effective = canonical.q2 * canonical.q2 / sum(value * value for value in q_values)
    root_mixture = sum(left * right for left, right in zip(green.pi_root, q_values, strict=True))
    response_fractions = tuple(value / base for value, base in zip(green.response, green.alpha, strict=True))
    log_height = math.ceil(math.log2(u))
    feature = {
        "n": n,
        "u": u,
        "sample_index": int(source["sample_index"]),
        "zone_rank": zone_rank,
        "plot_rank": "" if plot_rank is None else plot_rank,
        "floor_ratio": recorded_floor_ratio,
        "n_floor_ratio": float(source["n_floor_ratio"]),
        "row_median_floor_ratio": row_median,
        "zone_q_low": zone_low,
        "zone_q_high": zone_high,
        "bridge_q2": canonical.q2,
        "bridge_q_mean": canonical.q2 / u,
        "bridge_q_effective_support": q_effective,
        "bridge_max_height": max(heights),
        "bridge_mean_height": statistics.fmean(heights),
        "bridge_area": sum(heights),
        "bridge_zero_contacts": sum(height == 0 for height in heights),
        "bridge_below_2": sum(height < 2 for height in heights),
        "bridge_below_4": sum(height < 4 for height in heights),
        "bridge_below_log2u": sum(height < log_height for height in heights),
        "bridge_level_intervals": _level_interval_count(canonical.bridge),
        "one_run_count": len(one_runs),
        "max_one_run": max(one_runs),
        "max_zero_run": max(zero_runs),
        "transition_density": 2.0 * len(one_runs) / n,
        "gap_walk_range": _gap_walk_range(canonical.gaps),
        "bit_autocorr_1": _cyclic_autocorrelation(canonical.bits, 1),
        "bit_autocorr_2": _cyclic_autocorrelation(canonical.bits, 2),
        "bit_autocorr_4": _cyclic_autocorrelation(canonical.bits, 4),
        "bit_autocorr_8": _cyclic_autocorrelation(canonical.bits, 8),
        "green_root_mixture": root_mixture,
        "green_floor_ratio": green_floor_ratio,
        "green_weight_bias": root_mixture / (canonical.q2 / u),
        "green_response_mean_fraction": statistics.fmean(response_fractions),
        "green_response_max_fraction": max(response_fractions),
        "green_pi_effective_support": pi_effective,
        "canonical_word_hex": encode_word_hex(canonical.bits),
    }
    return feature, canonical, green


def _profile_rows(
    feature: dict[str, object],
    canonical: CanonicalWord,
    green: GreenProfile,
) -> Iterable[dict[str, object]]:
    u = int(feature["u"])
    phase_at_bit = []
    phase = -1
    for bit in canonical.bits:
        if bit:
            phase += 1
        phase_at_bit.append(phase)
    response_fractions = tuple(value / base for value, base in zip(green.response, green.alpha, strict=True))
    for bit_index, bit in enumerate(canonical.bits):
        odd_phase = phase_at_bit[bit_index]
        yield {
            "n": feature["n"],
            "u": u,
            "plot_rank": feature["plot_rank"],
            "sample_index": feature["sample_index"],
            "phase": bit_index,
            "bit": bit,
            "bridge_phase": odd_phase if bit else "",
            "bridge_height": canonical.bridge[odd_phase] if bit else "",
            "dyadic_height_weight": green.q_values[odd_phase] if bit else "",
            "green_pi_root": green.pi_root[odd_phase] if bit else "",
            "green_forcing": 1.0 - green.q_values[odd_phase] if bit else "",
            "green_response_fraction": response_fractions[odd_phase] if bit else "",
        }


def _write_progress(path: Path, *, row: tuple[int, int], completed: int, total: int, started: float) -> None:
    path.write_text(
        json.dumps(
            {
                "status": "running",
                "row": row,
                "completed": completed,
                "total": total,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
        )
        + "\n"
    )


def _load_requested_rows(input_path: Path, rows: list[int]) -> dict[int, list[dict[str, str]]]:
    requested = set(rows)
    grouped: dict[int, list[dict[str, str]]] = {n: [] for n in rows}
    with input_path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            n = int(row["n"])
            if n in requested:
                grouped[n].append(row)
    missing = [n for n in rows if not grouped[n]]
    if missing:
        raise ValueError(f"requested rows absent from input: {missing}")
    return grouped


def run_probe(args: argparse.Namespace) -> None:
    """Run the median-zone post-analysis with streaming durable outputs."""
    started = time.monotonic()
    input_path = Path(args.input_records)
    features_path = Path(args.output_features)
    profiles_path = Path(args.output_profiles)
    summaries_path = Path(args.output_summary)
    levels_path = Path(args.output_level_summary)
    progress_path = Path(args.progress)
    for path in (features_path, profiles_path, summaries_path, levels_path, progress_path):
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and not args.overwrite:
            raise FileExistsError(f"refusing to overwrite existing output: {path}")

    grouped = _load_requested_rows(input_path, args.rows)

    with (
        features_path.open("w", newline="") as features_handle,
        profiles_path.open("w", newline="") as profiles_handle,
        summaries_path.open("w", newline="") as summaries_handle,
        levels_path.open("w", newline="") as levels_handle,
    ):
        features_writer = csv.DictWriter(features_handle, fieldnames=FEATURE_FIELDS)
        profiles_writer = csv.DictWriter(profiles_handle, fieldnames=PROFILE_FIELDS)
        summaries_writer = csv.DictWriter(summaries_handle, fieldnames=SUMMARY_FIELDS)
        levels_writer = csv.DictWriter(levels_handle, fieldnames=LEVEL_SUMMARY_FIELDS)
        features_writer.writeheader()
        profiles_writer.writeheader()
        summaries_writer.writeheader()
        levels_writer.writeheader()
        features_handle.flush()
        profiles_handle.flush()
        summaries_handle.flush()
        levels_handle.flush()

        for n in args.rows:
            source_rows = grouped[n]
            floor_values = [float(row["floor_ratio"]) for row in source_rows]
            zone_low = _quantile(floor_values, args.zone_low)
            row_median = _quantile(floor_values, 0.5)
            zone_high = _quantile(floor_values, args.zone_high)
            zone = sorted(
                (row for row in source_rows if zone_low <= float(row["floor_ratio"]) <= zone_high),
                key=lambda row: (float(row["floor_ratio"]), int(row["sample_index"])),
            )
            chosen_indices = _evenly_spaced_indices(len(zone), args.plot_words)
            plot_ranks = {index: rank for rank, index in enumerate(sorted(chosen_indices))}
            row_features = []
            row_bridges = []
            last_heartbeat = started
            for zone_rank, source in enumerate(zone):
                feature, canonical, green = _feature_row(
                    source,
                    zone_rank=zone_rank,
                    plot_rank=plot_ranks.get(zone_rank),
                    row_median=row_median,
                    zone_low=zone_low,
                    zone_high=zone_high,
                )
                row_features.append(feature)
                row_bridges.append(canonical.bridge[:-1])
                features_writer.writerow(feature)
                if zone_rank in plot_ranks:
                    profiles_writer.writerows(_profile_rows(feature, canonical, green))
                completed = zone_rank + 1
                now = time.monotonic()
                should_flush = (
                    completed % args.flush_every == 0
                    or completed == len(zone)
                    or now - last_heartbeat >= args.heartbeat_seconds
                )
                if should_flush:
                    features_handle.flush()
                    profiles_handle.flush()
                    _write_progress(
                        progress_path,
                        row=(n, int(source["u"])),
                        completed=completed,
                        total=len(zone),
                        started=started,
                    )
                    print(
                        f"[progress] row=({n},{source['u']}) median-zone={completed}/{len(zone)} "
                        f"elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    last_heartbeat = now

            def values(field: str) -> list[float]:
                return [float(row[field]) for row in row_features]

            n_floor = values("n_floor_ratio")
            summaries_writer.writerow(
                {
                    "n": n,
                    "u": source_rows[0]["u"],
                    "source_samples": len(source_rows),
                    "zone_samples": len(zone),
                    "plot_samples": len(chosen_indices),
                    "zone_probability_low": args.zone_low,
                    "zone_probability_high": args.zone_high,
                    "floor_ratio_q_low": zone_low,
                    "floor_ratio_median": row_median,
                    "floor_ratio_q_high": zone_high,
                    "n_floor_ratio_mean": statistics.fmean(n_floor),
                    "bridge_q2_mean": statistics.fmean(values("bridge_q2")),
                    "bridge_q2_stdev": statistics.stdev(values("bridge_q2")),
                    "green_weight_bias_mean": statistics.fmean(values("green_weight_bias")),
                    "one_run_count_mean": statistics.fmean(values("one_run_count")),
                    "bridge_max_height_mean": statistics.fmean(values("bridge_max_height")),
                    "corr_n_floor_q2": _pearson(n_floor, values("bridge_q2")),
                    "corr_n_floor_run_count": _pearson(n_floor, values("one_run_count")),
                    "corr_n_floor_max_height": _pearson(n_floor, values("bridge_max_height")),
                    "corr_n_floor_green_root_mixture": _pearson(n_floor, values("green_root_mixture")),
                }
            )
            summaries_handle.flush()

            odd_steps = int(source_rows[0]["u"])
            max_level = math.ceil(math.log2(odd_steps)) + 12
            tail_bound = math.ldexp(float(odd_steps), -max_level)
            for height in range(1, max_level + 1):
                counts = [float(sum(value < height for value in bridge)) for bridge in row_bridges]
                levels_writer.writerow(
                    {
                        "n": n,
                        "u": odd_steps,
                        "zone_samples": len(zone),
                        "height": height,
                        "n_h_mean": statistics.fmean(counts),
                        "n_h_q10": _quantile(counts, 0.10),
                        "n_h_q50": _quantile(counts, 0.50),
                        "n_h_q90": _quantile(counts, 0.90),
                        "weighted_mean_contribution": math.ldexp(statistics.fmean(counts), -height),
                        "remaining_tail_bound": tail_bound if height == max_level else "",
                    }
                )
            levels_handle.flush()

    progress_path.write_text(
        json.dumps(
            {
                "status": "complete",
                "rows": args.rows,
                "zone_probability": [args.zone_low, args.zone_high],
                "plot_words_per_row": args.plot_words,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
        )
        + "\n"
    )
    print(f"[complete] elapsed={time.monotonic() - started:.1f}s", flush=True)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-records",
        default="working_data/average_word_floor/random_word_floor_records_20260716.csv",
    )
    parser.add_argument("--row", dest="rows", action="append", type=int)
    parser.add_argument("--zone-low", type=float, default=0.45)
    parser.add_argument("--zone-high", type=float, default=0.55)
    parser.add_argument("--plot-words", type=int, default=64)
    parser.add_argument("--flush-every", type=int, default=25)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-features",
        default="working_data/word_floor_exclusion/median_zone_word_features_20260716.csv",
    )
    parser.add_argument(
        "--output-profiles",
        default="working_data/word_floor_exclusion/median_zone_word_profiles_20260716.csv",
    )
    parser.add_argument(
        "--output-summary",
        default="working_data/word_floor_exclusion/median_zone_word_summary_20260716.csv",
    )
    parser.add_argument(
        "--output-level-summary",
        default="working_data/word_floor_exclusion/median_zone_level_summary_20260716.csv",
    )
    parser.add_argument(
        "--progress",
        default="working_data/word_floor_exclusion/median_zone_word_progress_20260716.json",
    )
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args(argv)
    if args.rows is None:
        args.rows = [149, 317, 1024]
    if not 0.0 <= args.zone_low < 0.5 < args.zone_high <= 1.0:
        parser.error("zone probabilities must straddle 0.5")
    if args.plot_words <= 0:
        parser.error("plot words must be positive")
    if args.flush_every <= 0 or args.heartbeat_seconds <= 0:
        parser.error("flush and heartbeat intervals must be positive")
    return args


if __name__ == "__main__":
    run_probe(parse_args())
