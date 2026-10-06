#!/usr/bin/env python3
"""Stream uniform fixed-row log-floor samples at very large rows."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import time
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path

import numpy as np

from collatz.high_epoch_math import near_critical_odd_steps
from collatz.rho_int import cyclic_floor_log2_from_int, cyclic_floor_record_from_int
from collatz.word_streams import balanced_positions


@dataclass(frozen=True)
class RowSpec:
    length: int
    samples: int


FIELDS = (
    "run_id",
    "row_n",
    "row_u",
    "sample_index",
    "seed",
    "word_sha256",
    "log2_root_rho_over_d",
    "log2_floor",
    "log2_ab_floor",
    "log2_floor_ratio",
    "n_floor_ratio",
    "closure_error",
    "elapsed_seconds",
)


def parse_row_spec(value: str) -> RowSpec:
    """Parse ``N:SAMPLES``."""
    try:
        length_text, samples_text = value.split(":", 1)
        spec = RowSpec(int(length_text), int(samples_text))
    except (TypeError, ValueError) as error:
        raise argparse.ArgumentTypeError("row must be N:SAMPLES") from error
    if spec.length <= 0 or spec.samples <= 0:
        raise argparse.ArgumentTypeError("row values must be positive")
    return spec


def positions_to_word_int(length: int, positions: np.ndarray | tuple[int, ...]) -> int:
    """Pack MSB-first one-bit positions into the repository integer encoding."""
    bits = np.zeros(length, dtype=np.uint8)
    bits[np.asarray(positions, dtype=np.int64)] = 1
    padding = 8 * ((length + 7) // 8) - length
    return int.from_bytes(np.packbits(bits).tobytes(), "big") >> padding


def quantile(values: list[float], probability: float) -> float:
    return float(np.quantile(np.asarray(values), probability))


def write_checkpoint(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def args_payload(args: argparse.Namespace) -> dict[str, object]:
    """Return JSON-safe probe arguments."""
    return {
        "rows": [asdict(item) for item in args.row],
        "seed": args.seed,
        "heartbeat_seconds": args.heartbeat_seconds,
        "closure_tolerance": args.closure_tolerance,
        "output_prefix": str(args.output_prefix),
    }


def run_probe(args: argparse.Namespace) -> tuple[Path, Path]:
    """Run the streaming panel and return raw and summary paths."""
    started = time.monotonic()
    run_id = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    output_prefix = Path(args.output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    raw_path = output_prefix.with_name(f"{output_prefix.name}_{run_id}.csv")
    checkpoint_path = output_prefix.with_name(f"{output_prefix.name}_{run_id}.checkpoint.json")
    summary_path = output_prefix.with_name(f"{output_prefix.name}_{run_id}_summary.md")
    rng = np.random.default_rng(args.seed)
    summaries = []
    total_completed = 0

    with raw_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        handle.flush()
        for spec in args.row:
            n = spec.length
            u = near_critical_odd_steps(n)
            ab_word = positions_to_word_int(n, balanced_positions(n, u))
            ab_floor_log2, ab_closure = cyclic_floor_log2_from_int(ab_word, n)
            if abs(ab_closure) > args.closure_tolerance:
                raise ArithmeticError(f"AB closure error {ab_closure} exceeds tolerance at n={n}")
            scaled_values = []
            closure_errors = []
            row_started = time.monotonic()
            last_progress = row_started
            for sample_index in range(spec.samples):
                positions = rng.choice(n, size=u, replace=False, shuffle=False)
                word = positions_to_word_int(n, positions)
                floor_record = cyclic_floor_record_from_int(word, n)
                floor_log2 = floor_record.log2_floor
                closure_error = floor_record.closure_error
                log2_ratio = floor_log2 - ab_floor_log2
                scaled = math.exp2(math.log2(n) + log2_ratio)
                elapsed = time.monotonic() - started
                encoded = word.to_bytes((n + 7) // 8, "big")
                writer.writerow(
                    {
                        "run_id": run_id,
                        "row_n": n,
                        "row_u": u,
                        "sample_index": sample_index,
                        "seed": args.seed,
                        "word_sha256": hashlib.sha256(encoded).hexdigest(),
                        "log2_root_rho_over_d": floor_record.log2_root_rho_over_d,
                        "log2_floor": floor_log2,
                        "log2_ab_floor": ab_floor_log2,
                        "log2_floor_ratio": log2_ratio,
                        "n_floor_ratio": scaled,
                        "closure_error": closure_error,
                        "elapsed_seconds": elapsed,
                    }
                )
                handle.flush()
                scaled_values.append(scaled)
                closure_errors.append(abs(closure_error))
                total_completed += 1
                now = time.monotonic()
                if now - last_progress >= args.heartbeat_seconds or sample_index + 1 == spec.samples:
                    print(
                        f"[progress] n={n} completed={sample_index + 1}/{spec.samples} "
                        f"total={total_completed} elapsed={elapsed:.1f}s",
                        flush=True,
                    )
                    write_checkpoint(
                        checkpoint_path,
                        {
                            "run_id": run_id,
                            "args": args_payload(args),
                            "active_row": asdict(spec),
                            "active_completed": sample_index + 1,
                            "total_completed": total_completed,
                            "raw_path": str(raw_path),
                            "status": "running",
                        },
                    )
                    last_progress = now
            scaled_stdev = float(np.std(scaled_values, ddof=1)) if spec.samples > 1 else 0.0
            summaries.append(
                {
                    "n": n,
                    "u": u,
                    "samples": spec.samples,
                    "ab_floor_log2": ab_floor_log2,
                    "scaled_p10": quantile(scaled_values, 0.10),
                    "scaled_p50": quantile(scaled_values, 0.50),
                    "scaled_p90": quantile(scaled_values, 0.90),
                    "scaled_mean": float(np.mean(scaled_values)),
                    "scaled_stdev": scaled_stdev,
                    "scaled_mean_se": scaled_stdev / math.sqrt(spec.samples),
                    "scaled_max": max(scaled_values),
                    "dkw_99": math.sqrt(math.log(200) / (2 * spec.samples)),
                    "max_closure_error": max(closure_errors),
                    "row_seconds": time.monotonic() - row_started,
                }
            )

    lines = [
        "# Large-row uniform log-floor panel",
        "",
        f"- run id: `{run_id}`",
        f"- seed: `{args.seed}`",
        f"- raw CSV: `{raw_path}`",
        "- population: independent uniform fixed-weight words at each stated row",
        "- statistic: $n$ times the AB-normalized cyclic floor",
        "",
        "| n | u | samples | mean | p10 | median | p90 | max | 99% DKW | max closure error | seconds |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in summaries:
        lines.append(
            f"| {row['n']} | {row['u']} | {row['samples']} | {row['scaled_mean']:.8g} | "
            f"{row['scaled_p10']:.8g} | "
            f"{row['scaled_p50']:.8g} | {row['scaled_p90']:.8g} | {row['scaled_max']:.8g} | "
            f"{row['dkw_99']:.7g} | {row['max_closure_error']:.3g} | {row['row_seconds']:.2f} |"
        )
    summary_path.write_text("\n".join(lines) + "\n")
    write_checkpoint(
        checkpoint_path,
        {
            "run_id": run_id,
            "args": args_payload(args),
            "total_completed": total_completed,
            "raw_path": str(raw_path),
            "summary_path": str(summary_path),
            "summaries": summaries,
            "status": "complete",
        },
    )
    print(f"saved {raw_path}", flush=True)
    print(f"saved {summary_path}", flush=True)
    return raw_path, summary_path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--row",
        action="append",
        type=parse_row_spec,
        default=[],
        help="row and sample budget as N:SAMPLES; repeatable",
    )
    parser.add_argument("--seed", type=int, default=2026071601)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--closure-tolerance", type=float, default=1e-6)
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/average_word_floor/large_row_log_floor"),
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not args.row:
        args.row = [RowSpec(10_000, 4000), RowSpec(100_000, 800), RowSpec(1_000_000, 200)]
    run_probe(args)


if __name__ == "__main__":
    main()
