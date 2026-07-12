"""Stream a long-range sampled CF continuation panel.

This probe continues after the exact full-DP CF rows become too large.  It
samples fixed-weight words for successive near-critical rows, tracks residue
occupancy and pair collisions, and converts the collision rate to the Parseval
CF-rms estimate

    rms^2 = (D * sum_r p_r^2 - 1) / (D - 1).

Only compact aggregate checkpoints are written; raw residues are not logged.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import random
import sys
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from math import ceil, comb, exp, log2, sqrt
from pathlib import Path
from time import monotonic

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.rho_modular import RhoModContext
from collatz.word_streams import uniform_fixed_row_positions, validate_row

DEFAULT_OUTPUT_PREFIX = Path("working_data/rho_divisibility/rho_cf_long_range_panel")


@dataclass
class RowState:
    """Streaming aggregate for one sampled row."""

    row_n: int
    row_u: int
    denominator: int
    total_words: int
    samples: int = 0
    occupied: int = 0
    collisions: int = 0


CSV_FIELDS = [
    "run_id",
    "updated_utc",
    "elapsed_seconds",
    "row_index",
    "row_n",
    "row_u",
    "denominator",
    "denominator_log2",
    "total_words",
    "total_log2",
    "samples",
    "target_samples",
    "requested_samples",
    "occupied",
    "occupied_frac",
    "poisson_pred",
    "poisson_err_pp",
    "collisions",
    "collision_rate",
    "collision_pred",
    "collision_ratio",
    "cf_rms_est",
    "cf_rms_pred",
    "cf_rms_ratio",
    "seed",
]


def utc_stamp() -> str:
    """Return compact UTC timestamp."""
    return datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")


def parse_row(text: str) -> tuple[int, int]:
    """Parse a row token written as n/u, n,u, or n:u."""
    for sep in ("/", ",", ":"):
        if sep in text:
            left, right = text.split(sep, 1)
            return int(left), int(right)
    raise argparse.ArgumentTypeError(f"row must look like n/u, n,u, or n:u: {text!r}")


def near_positive_row(n: int) -> tuple[int, int]:
    """Return the largest positive-denominator row for a fixed length."""
    if n <= 0:
        raise ValueError("n must be positive")
    # Start from floor(n / log2(3)) without importing decimal machinery.
    guess = max(1, int(n / log2(3)))
    while 2**n - 3 ** (guess + 1) > 0:
        guess += 1
    while 2**n - 3**guess <= 0:
        guess -= 1
    return n, guess


def auto_rows(start_n: int, end_n: int, *, stride: int) -> list[tuple[int, int]]:
    """Return near-critical positive rows over an inclusive n range."""
    if start_n <= 0 or end_n < start_n:
        raise ValueError("invalid n range")
    if stride <= 0:
        raise ValueError("stride must be positive")
    rows = [near_positive_row(n) for n in range(start_n, end_n + 1, stride)]
    for n, u in rows:
        validate_row(n, u)
    return rows


def append_csv_row(path: Path, row: dict[str, object]) -> None:
    """Append and flush one compact CSV row."""
    path.parent.mkdir(parents=True, exist_ok=True)
    write_header = not path.exists()
    with path.open("a", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        if write_header:
            writer.writeheader()
        writer.writerow({field: row.get(field, "") for field in CSV_FIELDS})
        handle.flush()


def append_jsonl(path: Path, row: dict[str, object]) -> None:
    """Append and flush one compact JSONL row."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as handle:
        handle.write(json.dumps(row, sort_keys=True) + "\n")
        handle.flush()


def write_json(path: Path, payload: dict[str, object]) -> None:
    """Write a durable JSON checkpoint."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")


def metric_row(
    *,
    run_id: str,
    updated_utc: str,
    elapsed_seconds: float,
    row_index: int,
    state: RowState,
    target_samples: int,
    requested_samples: int,
    seed: int,
) -> dict[str, object]:
    """Return graph-ready metrics for one row state."""
    d = state.denominator
    samples = state.samples
    pairs = samples * (samples - 1) // 2
    occupied_frac = state.occupied / d if d else 0.0
    poisson_pred = 1.0 - exp(-samples / d) if d else 0.0
    collision_rate = state.collisions / pairs if pairs else 0.0
    collision_pred = 1.0 / state.total_words + 1.0 / d
    cf_rms_sq = (d * collision_rate - 1.0) / (d - 1) if d > 1 and pairs else 0.0
    cf_rms_est = sqrt(max(0.0, cf_rms_sq))
    cf_rms_pred = 1.0 / sqrt(state.total_words)
    return {
        "run_id": run_id,
        "updated_utc": updated_utc,
        "elapsed_seconds": round(elapsed_seconds, 6),
        "row_index": row_index,
        "row_n": state.row_n,
        "row_u": state.row_u,
        "denominator": d,
        "denominator_log2": round(log2(d), 6),
        "total_words": state.total_words,
        "total_log2": round(log2(state.total_words), 6),
        "samples": samples,
        "target_samples": target_samples,
        "requested_samples": requested_samples,
        "occupied": state.occupied,
        "occupied_frac": occupied_frac,
        "poisson_pred": poisson_pred,
        "poisson_err_pp": abs(occupied_frac - poisson_pred) * 100.0,
        "collisions": state.collisions,
        "collision_rate": collision_rate,
        "collision_pred": collision_pred,
        "collision_ratio": collision_rate / collision_pred if collision_pred else 0.0,
        "cf_rms_est": cf_rms_est,
        "cf_rms_pred": cf_rms_pred,
        "cf_rms_ratio": cf_rms_est / cf_rms_pred if cf_rms_pred else 0.0,
        "seed": seed,
    }


def write_summary(
    path: Path,
    *,
    run_id: str,
    csv_path: Path,
    jsonl_path: Path | None,
    checkpoint_path: Path,
    script_path: Path,
    rows: list[tuple[int, int]],
    command: str,
    screen_name: str,
) -> None:
    """Write the working-data run summary."""
    row_text = ", ".join(f"({n},{u})" for n, u in rows)
    path.write_text(
        "# Rho CF Long-Range Panel\n\n"
        f"- run_id: `{run_id}`\n"
        f"- screen session: `{screen_name}`\n"
        f"- rows: `{row_text}`\n"
        f"- CSV checkpoints: `{csv_path}`\n"
        f"- JSONL checkpoints: `{jsonl_path if jsonl_path is not None else 'disabled'}`\n"
        f"- checkpoint: `{checkpoint_path}`\n"
        f"- launch script: `{script_path}`\n"
        f"- command: `{command}`\n\n"
        "Status commands:\n\n"
        "```bash\n"
        f"screen -ls | rg {screen_name}\n"
        f"tail -n 80 {csv_path.with_suffix('.stdout.log')}\n"
        f"cat {checkpoint_path}\n"
        "```\n\n"
        "Interpretation: `collision_rate` estimates $\\sum_r p_r^2$; "
        "`cf_rms_est` converts that estimate through Parseval to a sampled "
        "nontrivial CF-rms panel.  This is the continuation regime after the "
        "exact full-DP CF rows become too large.\n"
    )


def process_row(
    *,
    run_id: str,
    row_index: int,
    n: int,
    u: int,
    target_samples: int,
    target_expected_collisions: float,
    sample_fraction_denominator: int,
    chunk_size: int,
    seed: int,
    csv_path: Path,
    jsonl_path: Path,
    checkpoint_path: Path,
    started: float,
    max_seconds: float | None,
    heartbeat_seconds: float,
    states: list[RowState],
    write_jsonl_rows: bool,
) -> bool:
    """Stream samples for one row. Return False when time budget is exhausted."""
    d = 2**n - 3**u
    total = comb(n, u)
    requested_samples = target_samples
    if target_expected_collisions > 0:
        collision_pred = 1.0 / total + 1.0 / d
        target_samples = min(
            target_samples,
            max(2, ceil(sqrt(2.0 * target_expected_collisions / collision_pred))),
        )
    if sample_fraction_denominator > 0:
        target_samples = min(target_samples, max(1, total // sample_fraction_denominator))
    state = RowState(row_n=n, row_u=u, denominator=d, total_words=total)
    states.append(state)
    counts: dict[int, int] = {}
    context = RhoModContext(odd_steps=u, modulus=d)
    rng = random.Random(seed)
    last_heartbeat = monotonic()

    print(
        f"[row-start] index={row_index} row=({n},{u}) D={d:,} "
        f"C={total:,} target={target_samples:,} requested={requested_samples:,}",
        flush=True,
    )
    while state.samples < target_samples:
        now = monotonic()
        if max_seconds is not None and now - started >= max_seconds:
            print("[time-budget] stopping before next chunk", flush=True)
            return False

        take = min(chunk_size, target_samples - state.samples)
        for _ in range(take):
            positions = uniform_fixed_row_positions(n, u, rng=rng)
            residue = int(context.numerator_mod(positions))
            previous = counts.get(residue, 0)
            state.collisions += previous
            if previous == 0:
                state.occupied += 1
            counts[residue] = previous + 1
        state.samples += take

        updated = datetime.now(UTC).isoformat(timespec="seconds")
        row = metric_row(
            run_id=run_id,
            updated_utc=updated,
            elapsed_seconds=monotonic() - started,
            row_index=row_index,
            state=state,
            target_samples=target_samples,
            requested_samples=requested_samples,
            seed=seed,
        )
        append_csv_row(csv_path, row)
        if write_jsonl_rows:
            append_jsonl(jsonl_path, row)
        write_json(
            checkpoint_path,
            {
                "run_id": run_id,
                "updated_utc": updated,
                "current_row_index": row_index,
                "current_row": [n, u],
                "current_metrics": row,
                "completed_rows": [asdict(item) for item in states[:-1]],
                "partial_rows": [asdict(item) for item in states],
            },
        )

        if monotonic() - last_heartbeat >= heartbeat_seconds:
            print(
                f"[heartbeat] row=({n},{u}) samples={state.samples:,}/{target_samples:,} "
                f"cf_ratio={row['cf_rms_ratio']:.3f} "
                f"occ_err_pp={row['poisson_err_pp']:.3f} "
                f"elapsed={row['elapsed_seconds']:.1f}s",
                flush=True,
            )
            last_heartbeat = monotonic()

    print(f"[row-done] index={row_index} row=({n},{u}) samples={state.samples:,}", flush=True)
    return True


def stream_panel(args: argparse.Namespace) -> None:
    """Run the streaming long-range CF panel."""
    run_id = utc_stamp()
    output_prefix = args.output_prefix
    csv_path = output_prefix.parent / f"{output_prefix.name}_{run_id}.csv"
    jsonl_path = output_prefix.parent / f"{output_prefix.name}_{run_id}.jsonl"
    checkpoint_path = output_prefix.parent / f"{output_prefix.name}_{run_id}.checkpoint.json"
    summary_path = output_prefix.parent / f"{output_prefix.name}_summary.md"
    script_path = output_prefix.parent / f"run_{output_prefix.name}_{run_id}.zsh"
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    rows = [parse_row(row) for row in args.rows] if args.rows else auto_rows(
        args.start_n,
        args.end_n,
        stride=args.stride,
    )
    rows = [(n, u) for n, u in rows if 2**n - 3**u > 0]
    for n, u in rows:
        validate_row(n, u)

    command_parts = ["uv", "run", "python", *sys.argv]
    command = " ".join(json.dumps(part) for part in command_parts)
    script_path.write_text(
        "#!/bin/zsh\n"
        "set -euo pipefail\n"
        f"{command} > {csv_path.with_suffix('.stdout.log')} "
        f"2> {csv_path.with_suffix('.stderr.log')}\n"
    )
    script_path.chmod(0o755)
    screen_name = f"rho_cf_panel_{run_id}"
    write_summary(
        summary_path,
        run_id=run_id,
        csv_path=csv_path,
        jsonl_path=jsonl_path if args.write_jsonl else None,
        checkpoint_path=checkpoint_path,
        script_path=script_path,
        rows=rows,
        command=command,
        screen_name=screen_name,
    )

    print(f"[start] run_id={run_id} rows={len(rows)}", flush=True)
    print(f"[output] csv={csv_path}", flush=True)
    print(f"[output] jsonl={jsonl_path if args.write_jsonl else 'disabled'}", flush=True)
    print(f"[output] checkpoint={checkpoint_path}", flush=True)
    print(f"[output] summary={summary_path}", flush=True)
    print(f"[output] script={script_path}", flush=True)

    started = monotonic()
    states: list[RowState] = []
    for index, (n, u) in enumerate(rows, 1):
        row_seed = args.seed + index * 1_000_003
        keep_going = process_row(
            run_id=run_id,
            row_index=index,
            n=n,
            u=u,
            target_samples=args.samples_per_row,
            target_expected_collisions=args.target_expected_collisions,
            sample_fraction_denominator=args.sample_fraction_denominator,
            chunk_size=args.chunk_size,
            seed=row_seed,
            csv_path=csv_path,
            jsonl_path=jsonl_path,
            checkpoint_path=checkpoint_path,
            started=started,
            max_seconds=args.max_seconds,
            heartbeat_seconds=args.heartbeat_seconds,
            states=states,
            write_jsonl_rows=args.write_jsonl,
        )
        if not keep_going:
            break
    print(f"[done] elapsed={monotonic() - started:.1f}s rows_started={len(states)}", flush=True)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", default=None, help="Explicit rows, e.g. 25/15 26/16")
    parser.add_argument("--start-n", type=int, default=25)
    parser.add_argument("--end-n", type=int, default=60)
    parser.add_argument("--stride", type=int, default=1)
    parser.add_argument("--samples-per-row", type=int, default=500_000)
    parser.add_argument(
        "--target-expected-collisions",
        type=float,
        default=0.0,
        help=(
            "If positive, reduce each row's target to the sample count expected "
            "to produce this many pair collisions under the uniform baseline."
        ),
    )
    parser.add_argument(
        "--sample-fraction-denominator",
        type=int,
        default=5,
        help="Cap row samples at C(n,u)/this value; use 0 to disable.",
    )
    parser.add_argument("--chunk-size", type=int, default=2_000)
    parser.add_argument("--seed", type=int, default=20260712)
    parser.add_argument("--max-seconds", type=float, default=None)
    parser.add_argument("--heartbeat-seconds", type=float, default=10.0)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    parser.add_argument("--write-jsonl", action="store_true", help="Also write JSONL checkpoint rows.")
    args = parser.parse_args(argv)

    if args.samples_per_row <= 0:
        raise SystemExit("--samples-per-row must be positive")
    if args.target_expected_collisions < 0:
        raise SystemExit("--target-expected-collisions must be non-negative")
    if args.sample_fraction_denominator < 0:
        raise SystemExit("--sample-fraction-denominator must be non-negative")
    if args.chunk_size <= 0:
        raise SystemExit("--chunk-size must be positive")
    if args.heartbeat_seconds <= 0:
        raise SystemExit("--heartbeat-seconds must be positive")
    stream_panel(args)


if __name__ == "__main__":
    main()
