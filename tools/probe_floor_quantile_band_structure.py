#!/usr/bin/env python3
"""Compare canonical bridge structure across matched empirical floor bands."""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import time
from dataclasses import dataclass
from pathlib import Path

from tools.probe_median_zone_word_structure import (
    FEATURE_FIELDS,
    PROFILE_FIELDS,
    _evenly_spaced_indices,
    _feature_row,
    _load_requested_rows,
    _pearson,
    _profile_rows,
    _quantile,
)

BAND_FEATURE_FIELDS = ("band", "band_center", "global_rank", "band_rank", *FEATURE_FIELDS)
BAND_PROFILE_FIELDS = ("band", "band_center", "global_rank", "band_rank", *PROFILE_FIELDS)
BAND_SUMMARY_FIELDS = (
    "n",
    "u",
    "source_samples",
    "band",
    "band_center",
    "rank_start",
    "rank_end_exclusive",
    "band_samples",
    "floor_ratio_min",
    "floor_ratio_median",
    "floor_ratio_max",
    "n_floor_ratio_mean",
    "n_floor_ratio_q10",
    "n_floor_ratio_median",
    "n_floor_ratio_q90",
    "bridge_q2_mean",
    "bridge_q2_q10",
    "bridge_q2_median",
    "bridge_q2_q90",
    "green_weight_bias_mean",
    "bridge_below_1_mean",
    "bridge_below_2_mean",
    "bridge_below_4_mean",
    "bridge_max_height_mean",
    "one_run_count_mean",
    "corr_n_floor_q2",
)
BAND_LEVEL_FIELDS = (
    "n",
    "u",
    "band",
    "band_center",
    "band_samples",
    "height",
    "n_h_mean",
    "n_h_q10",
    "n_h_q50",
    "n_h_q90",
    "weighted_mean_contribution",
    "cumulative_mean_contribution",
    "remaining_tail_bound",
)


@dataclass(frozen=True)
class BandSpec:
    """One fixed-size window centered at an empirical rank fraction."""

    name: str
    center: float


DEFAULT_BANDS = (
    BandSpec("low", 0.10),
    BandSpec("median", 0.50),
    BandSpec("upper", 0.90),
    BandSpec("tail", 0.985),
)


def _rank_window(size: int, count: int, center: float) -> tuple[int, int]:
    if not 0.0 < center < 1.0:
        raise ValueError("band center must lie strictly between zero and one")
    if not 0 < count <= size:
        raise ValueError("band size must be positive and no larger than the source")
    start = int(center * size - count / 2)
    start = min(max(start, 0), size - count)
    return start, start + count


def _write_progress(
    path: Path,
    *,
    row: tuple[int, int],
    band: str,
    completed: int,
    total: int,
    started: float,
) -> None:
    path.write_text(
        json.dumps(
            {
                "status": "running",
                "row": row,
                "band": band,
                "completed": completed,
                "total": total,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
        )
        + "\n"
    )


def _parse_band(value: str) -> BandSpec:
    try:
        name, center_text = value.split(":", 1)
        center = float(center_text)
    except ValueError as error:
        raise argparse.ArgumentTypeError("band must have form NAME:CENTER") from error
    if not name or not 0.0 < center < 1.0:
        raise argparse.ArgumentTypeError("band name must be nonempty and center in (0,1)")
    return BandSpec(name, center)


def _prepare_paths(args: argparse.Namespace) -> dict[str, Path]:
    paths = {
        "features": Path(args.output_features),
        "profiles": Path(args.output_profiles),
        "summary": Path(args.output_summary),
        "levels": Path(args.output_level_summary),
        "progress": Path(args.progress),
    }
    for path in paths.values():
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and not args.overwrite:
            raise FileExistsError(f"refusing to overwrite existing output: {path}")
    return paths


def _write_band_reports(
    *,
    summary_writer: csv.DictWriter,
    level_writer: csv.DictWriter,
    n: int,
    u: int,
    source_samples: int,
    band: BandSpec,
    rank_start: int,
    rank_end: int,
    features: list[dict[str, object]],
    bridges: list[tuple[int, ...]],
) -> None:
    def values(field: str) -> list[float]:
        return [float(row[field]) for row in features]

    floors = values("floor_ratio")
    n_floors = values("n_floor_ratio")
    q2_values = values("bridge_q2")
    summary_writer.writerow(
        {
            "n": n,
            "u": u,
            "source_samples": source_samples,
            "band": band.name,
            "band_center": band.center,
            "rank_start": rank_start,
            "rank_end_exclusive": rank_end,
            "band_samples": len(features),
            "floor_ratio_min": min(floors),
            "floor_ratio_median": _quantile(floors, 0.5),
            "floor_ratio_max": max(floors),
            "n_floor_ratio_mean": statistics.fmean(n_floors),
            "n_floor_ratio_q10": _quantile(n_floors, 0.1),
            "n_floor_ratio_median": _quantile(n_floors, 0.5),
            "n_floor_ratio_q90": _quantile(n_floors, 0.9),
            "bridge_q2_mean": statistics.fmean(q2_values),
            "bridge_q2_q10": _quantile(q2_values, 0.1),
            "bridge_q2_median": _quantile(q2_values, 0.5),
            "bridge_q2_q90": _quantile(q2_values, 0.9),
            "green_weight_bias_mean": statistics.fmean(values("green_weight_bias")),
            "bridge_below_1_mean": statistics.fmean(values("bridge_zero_contacts")),
            "bridge_below_2_mean": statistics.fmean(values("bridge_below_2")),
            "bridge_below_4_mean": statistics.fmean(values("bridge_below_4")),
            "bridge_max_height_mean": statistics.fmean(values("bridge_max_height")),
            "one_run_count_mean": statistics.fmean(values("one_run_count")),
            "corr_n_floor_q2": _pearson(n_floors, q2_values),
        }
    )

    max_level = math.ceil(math.log2(u)) + 12
    cumulative = 0.0
    for height in range(1, max_level + 1):
        counts = [float(sum(value < height for value in bridge)) for bridge in bridges]
        contribution = math.ldexp(statistics.fmean(counts), -height)
        cumulative += contribution
        level_writer.writerow(
            {
                "n": n,
                "u": u,
                "band": band.name,
                "band_center": band.center,
                "band_samples": len(features),
                "height": height,
                "n_h_mean": statistics.fmean(counts),
                "n_h_q10": _quantile(counts, 0.10),
                "n_h_q50": _quantile(counts, 0.50),
                "n_h_q90": _quantile(counts, 0.90),
                "weighted_mean_contribution": contribution,
                "cumulative_mean_contribution": cumulative,
                "remaining_tail_bound": math.ldexp(float(u), -max_level) if height == max_level else "",
            }
        )


def run_probe(args: argparse.Namespace) -> None:
    """Run matched rank-band analysis with streaming checkpoints."""
    started = time.monotonic()
    paths = _prepare_paths(args)

    grouped = _load_requested_rows(Path(args.input_records), args.rows)
    total = len(args.rows) * len(args.bands) * args.band_size
    accepted = 0
    last_heartbeat = started

    with (
        paths["features"].open("w", newline="") as feature_handle,
        paths["profiles"].open("w", newline="") as profile_handle,
        paths["summary"].open("w", newline="") as summary_handle,
        paths["levels"].open("w", newline="") as level_handle,
    ):
        feature_writer = csv.DictWriter(feature_handle, fieldnames=BAND_FEATURE_FIELDS)
        profile_writer = csv.DictWriter(profile_handle, fieldnames=BAND_PROFILE_FIELDS)
        summary_writer = csv.DictWriter(summary_handle, fieldnames=BAND_SUMMARY_FIELDS)
        level_writer = csv.DictWriter(level_handle, fieldnames=BAND_LEVEL_FIELDS)
        for writer in (feature_writer, profile_writer, summary_writer, level_writer):
            writer.writeheader()
        for handle in (feature_handle, profile_handle, summary_handle, level_handle):
            handle.flush()

        for n in args.rows:
            source_rows = sorted(
                grouped[n],
                key=lambda row: (float(row["floor_ratio"]), int(row["sample_index"])),
            )
            if args.band_size > len(source_rows):
                raise ValueError(f"band size exceeds source count for row {n}")
            row_median = _quantile([float(row["floor_ratio"]) for row in source_rows], 0.5)
            for band in args.bands:
                rank_start, rank_end = _rank_window(len(source_rows), args.band_size, band.center)
                selected = source_rows[rank_start:rank_end]
                floor_low = float(selected[0]["floor_ratio"])
                floor_high = float(selected[-1]["floor_ratio"])
                plot_indices = _evenly_spaced_indices(len(selected), args.plot_words)
                plot_ranks = {index: rank for rank, index in enumerate(sorted(plot_indices))}
                band_features: list[dict[str, object]] = []
                band_bridges: list[tuple[int, ...]] = []

                for band_rank, source in enumerate(selected):
                    feature, canonical, green = _feature_row(
                        source,
                        zone_rank=band_rank,
                        plot_rank=plot_ranks.get(band_rank),
                        row_median=row_median,
                        zone_low=floor_low,
                        zone_high=floor_high,
                    )
                    global_rank = rank_start + band_rank
                    band_features.append(feature)
                    band_bridges.append(canonical.bridge[:-1])
                    feature_writer.writerow(
                        {
                            "band": band.name,
                            "band_center": band.center,
                            "global_rank": global_rank,
                            "band_rank": band_rank,
                            **feature,
                        }
                    )
                    if band_rank in plot_indices:
                        for profile in _profile_rows(feature, canonical, green):
                            profile_writer.writerow(
                                {
                                    "band": band.name,
                                    "band_center": band.center,
                                    "global_rank": global_rank,
                                    "band_rank": band_rank,
                                    **profile,
                                }
                            )
                    accepted += 1
                    now = time.monotonic()
                    if (
                        accepted % args.flush_every == 0
                        or accepted == total
                        or now - last_heartbeat >= args.heartbeat_seconds
                    ):
                        feature_handle.flush()
                        profile_handle.flush()
                        _write_progress(
                            paths["progress"],
                            row=(n, int(source["u"])),
                            band=band.name,
                            completed=accepted,
                            total=total,
                            started=started,
                        )
                        print(
                            f"[progress] row=({n},{source['u']}) band={band.name} "
                            f"accepted={accepted}/{total} elapsed={now - started:.1f}s",
                            flush=True,
                        )
                        last_heartbeat = now

                _write_band_reports(
                    summary_writer=summary_writer,
                    level_writer=level_writer,
                    n=n,
                    u=int(source_rows[0]["u"]),
                    source_samples=len(source_rows),
                    band=band,
                    rank_start=rank_start,
                    rank_end=rank_end,
                    features=band_features,
                    bridges=band_bridges,
                )
                summary_handle.flush()
                level_handle.flush()

    paths["progress"].write_text(
        json.dumps(
            {
                "status": "complete",
                "rows": args.rows,
                "bands": [{"name": band.name, "center": band.center} for band in args.bands],
                "band_size": args.band_size,
                "accepted": accepted,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
        )
        + "\n"
    )
    print(f"[complete] accepted={accepted} elapsed={time.monotonic() - started:.1f}s", flush=True)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-records",
        default="working_data/average_word_floor/random_word_floor_records_20260716.csv",
    )
    parser.add_argument("--row", dest="rows", action="append", type=int)
    parser.add_argument("--band", dest="bands", action="append", type=_parse_band)
    parser.add_argument("--band-size", type=int, default=300)
    parser.add_argument("--plot-words", type=int, default=32)
    parser.add_argument("--flush-every", type=int, default=25)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-features",
        default="working_data/word_floor_exclusion/quantile_band_word_features_20260716.csv",
    )
    parser.add_argument(
        "--output-profiles",
        default="working_data/word_floor_exclusion/quantile_band_word_profiles_20260716.csv",
    )
    parser.add_argument(
        "--output-summary",
        default="working_data/word_floor_exclusion/quantile_band_summary_20260716.csv",
    )
    parser.add_argument(
        "--output-level-summary",
        default="working_data/word_floor_exclusion/quantile_band_level_summary_20260716.csv",
    )
    parser.add_argument(
        "--progress",
        default="working_data/word_floor_exclusion/quantile_band_progress_20260716.json",
    )
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args(argv)
    if args.rows is None:
        args.rows = [233, 401, 485]
    if args.bands is None:
        args.bands = list(DEFAULT_BANDS)
    if args.band_size <= 0 or args.plot_words <= 0:
        parser.error("band size and plot words must be positive")
    if args.plot_words > args.band_size:
        parser.error("plot words cannot exceed band size")
    if args.flush_every <= 0 or args.heartbeat_seconds <= 0:
        parser.error("flush and heartbeat intervals must be positive")
    if len({band.name for band in args.bands}) != len(args.bands):
        parser.error("band names must be unique")
    return args


if __name__ == "__main__":
    run_probe(parse_args())
