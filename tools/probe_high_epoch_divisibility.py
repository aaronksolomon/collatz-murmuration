"""Stream high-epoch divisibility samples using position-stream words."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path
from time import monotonic

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.high_epoch_math import denominator_data, mpfr_log2_int, near_critical_odd_steps
from collatz.rho_modular import RhoModContext, rho_divisibility_record
from collatz.word_streams import sample_positions, validate_row

DEFAULT_OUTPUT_PREFIX = Path("working_data/rho_divisibility/high_epoch_divisibility")
EPOCH_LENGTHS = {
    "A_1e4": 10_000,
    "B_1e6": 1_000_000,
}
RECORD_MODES = {"full", "compact", "hits"}


def utc_stamp() -> str:
    """Return compact UTC timestamp."""
    return datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")


def append_jsonl(path: Path, row: dict[str, object]) -> None:
    """Append and flush one JSONL row."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as handle:
        handle.write(json.dumps(row, sort_keys=True) + "\n")
        handle.flush()


def write_json(path: Path, payload: dict[str, object]) -> None:
    """Write a durable JSON file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")


def write_summary(
    path: Path,
    *,
    run_id: str,
    jsonl_path: Path,
    aggregate_path: Path,
    checkpoint_path: Path,
    script_path: Path,
    records_written: int,
    rows_written: int,
    best_q0_bits: str | None,
) -> None:
    """Write the high-epoch run summary."""
    path.write_text(
        "# High-Epoch Divisibility Probe\n\n"
        f"- run_id: `{run_id}`\n"
        f"- JSONL: `{jsonl_path}`\n"
        f"- aggregate JSONL: `{aggregate_path}`\n"
        f"- checkpoint: `{checkpoint_path}`\n"
        f"- launch script: `{script_path}`\n"
        f"- records scanned: `{records_written}`\n"
        f"- rows written: `{rows_written}`\n"
        f"- best q0 bits observed: `{best_q0_bits}`\n\n"
        "Status commands:\n\n"
        "```bash\n"
        f"screen -ls | rg high_epoch_div_{run_id}\n"
        f"tail -n 80 {jsonl_path.with_suffix('.stdout.log')}\n"
        f"cat {checkpoint_path}\n"
        "```\n"
    )


def aggregate_snapshot(
    *,
    run_id: str,
    epoch: str,
    length: int,
    odd_steps: int,
    multiplier: int,
    records_scanned: int,
    rows_written: int,
    elapsed_seconds: float,
    aggregate: dict[str, dict[str, object]],
) -> dict[str, object]:
    """Return one compact aggregate snapshot for graphing."""
    families = {}
    for family, stats in aggregate.items():
        records = int(stats.get("records", 0))
        hits = int(stats.get("hits", 0))
        families[family] = {
            "records": records,
            "hits": hits,
            "hit_rate": hits / records if records else 0.0,
            "max_absorbed_bits": float(stats.get("max_absorbed_bits", 0.0)),
            "min_q0_bits": stats.get("min_q0_bits"),
            "gcd_counts": stats.get("gcd_counts", {}),
        }
    return {
        "run_id": run_id,
        "epoch": epoch,
        "row_n": length,
        "row_u": odd_steps,
        "multiplier": multiplier,
        "records_scanned": records_scanned,
        "rows_written": rows_written,
        "elapsed_seconds": round(elapsed_seconds, 6),
        "families": families,
    }


def update_aggregate(
    aggregate: dict[str, dict[str, object]],
    *,
    family: str,
    absorbed_bits: str,
    q0_bits: str,
    gcd_text: str,
) -> None:
    """Update per-family aggregate stats."""
    stats = aggregate[family]
    stats["records"] = int(stats.get("records", 0)) + 1
    absorbed = float(absorbed_bits)
    q0 = float(q0_bits)
    if absorbed > 0:
        stats["hits"] = int(stats.get("hits", 0)) + 1
    stats["max_absorbed_bits"] = max(float(stats.get("max_absorbed_bits", 0.0)), absorbed)
    previous_min = stats.get("min_q0_bits")
    stats["min_q0_bits"] = q0 if previous_min is None else min(float(previous_min), q0)
    gcd_counts = stats.setdefault("gcd_counts", {})
    if isinstance(gcd_counts, dict):
        gcd_counts[gcd_text] = int(gcd_counts.get(gcd_text, 0)) + 1


def output_row(
    *,
    mode: str,
    run_id: str,
    epoch: str,
    length: int,
    odd_steps: int,
    multiplier: int,
    sample: object,
    sample_index: int,
    denominator_bits: int,
    denominator_log2: str,
    record: object,
    rho_status: str,
    full_rho_bits: int | None,
    precision_bits: int,
    elapsed_seconds: float,
) -> dict[str, object] | None:
    """Return a JSONL output row for the selected record mode."""
    gcd_text = str(record.gcd_value)
    if mode == "hits" and gcd_text == "1":
        return None
    base = {
        "run_id": run_id,
        "epoch": epoch,
        "row_n": length,
        "row_u": odd_steps,
        "multiplier": multiplier,
        "sampler": asdict(sample) | {"positions": None},
        "sample_index": sample_index,
        "denominator_bits": denominator_bits,
        "denominator_log2": denominator_log2,
        "gcd": gcd_text,
        "absorbed_bits": record.absorbed_bits,
        "q0_bits": record.q0_bits,
        "rho_status": rho_status,
        "full_rho_bits": full_rho_bits,
        "precision_bits": precision_bits,
        "elapsed_seconds": round(elapsed_seconds, 6),
    }
    if mode == "full":
        base["rho_mod_D"] = str(record.rho_mod_denominator)
        base["q0"] = str(record.q0)
    return base


def row_from_args(args: argparse.Namespace) -> tuple[str, int, int]:
    """Resolve epoch/row arguments."""
    if args.length is not None:
        length = args.length
        epoch = args.epoch or f"custom_{length}"
    else:
        epoch = args.epoch or "A_1e4"
        length = EPOCH_LENGTHS[epoch]
    odd_steps = args.odd_steps
    if odd_steps is None:
        odd_steps = near_critical_odd_steps(length, multiplier=args.multiplier)
    validate_row(length, odd_steps)
    return epoch, length, odd_steps


def sample_seed(base_seed: int, *, sample_index: int, family_index: int) -> int:
    """Return deterministic per-sample seed."""
    return base_seed + sample_index * 1_000_003 + family_index * 10_007


def stream_probe(args: argparse.Namespace) -> None:
    """Run the high-epoch streaming probe."""
    epoch, length, odd_steps = row_from_args(args)
    run_id = utc_stamp()
    output_prefix = args.output_prefix
    jsonl_path = output_prefix.parent / f"{output_prefix.name}_{run_id}.jsonl"
    aggregate_path = output_prefix.parent / f"{output_prefix.name}_{run_id}.aggregate.jsonl"
    checkpoint_path = output_prefix.parent / f"{output_prefix.name}_{run_id}.checkpoint.json"
    summary_path = output_prefix.parent / f"{output_prefix.name}_summary.md"
    script_path = output_prefix.parent / f"run_{output_prefix.name}_{run_id}.zsh"
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    argv_text = " ".join(json.dumps(part) for part in ["uv", "run", "python", *sys.argv])
    script_path.write_text(
        "#!/bin/zsh\n"
        "set -euo pipefail\n"
        f"{argv_text} > {jsonl_path.with_suffix('.stdout.log')} "
        f"2> {jsonl_path.with_suffix('.stderr.log')}\n"
    )

    print(f"[start] run_id={run_id} epoch={epoch} row=({length},{odd_steps})", flush=True)
    print(f"[output] jsonl={jsonl_path}", flush=True)
    print(f"[output] aggregate_jsonl={aggregate_path}", flush=True)
    print(f"[output] checkpoint={checkpoint_path}", flush=True)
    print(f"[output] summary={summary_path}", flush=True)
    print(f"[output] script={script_path}", flush=True)

    denominator = denominator_data(length, odd_steps, multiplier=args.multiplier)
    denominator_log2 = mpfr_log2_int(denominator.denominator, precision_bits=args.precision_bits)
    rho_context = RhoModContext(
        odd_steps=odd_steps,
        modulus=abs(denominator.denominator),
        multiplier=args.multiplier,
    )
    families = tuple(args.family)
    started = monotonic()
    last_heartbeat = started
    records_written = 0
    rows_written = 0
    best_q0_bits: str | None = None
    aggregate: dict[str, dict[str, object]] = defaultdict(dict)
    write_summary(
        summary_path,
        run_id=run_id,
        jsonl_path=jsonl_path,
        aggregate_path=aggregate_path,
        checkpoint_path=checkpoint_path,
        script_path=script_path,
        records_written=0,
        rows_written=0,
        best_q0_bits=None,
    )

    sample_index = 0
    while sample_index < args.samples:
        if args.max_seconds is not None and monotonic() - started >= args.max_seconds:
            break
        for family_index, family in enumerate(families):
            if args.max_seconds is not None and monotonic() - started >= args.max_seconds:
                break
            seed = sample_seed(args.seed, sample_index=sample_index, family_index=family_index)
            sample = sample_positions(
                family=family,
                length=length,
                odd_steps=odd_steps,
                seed=seed,
                exchanges=args.exchanges,
                radius=args.exchange_radius,
                defect_size=args.defect_size,
                band_width=args.band_width,
                suffix_length=args.suffix_length,
            )
            include_full_rho = args.include_full_rho and length <= args.full_rho_max_length
            record = rho_divisibility_record(
                sample.positions,
                length=length,
                odd_steps=odd_steps,
                denominator=denominator.denominator,
                multiplier=args.multiplier,
                context=rho_context,
                include_full_rho=include_full_rho,
                precision_bits=args.precision_bits,
            )
            records_written += 1
            update_aggregate(
                aggregate,
                family=family,
                absorbed_bits=record.absorbed_bits,
                q0_bits=record.q0_bits,
                gcd_text=str(record.gcd_value),
            )
            row = output_row(
                mode=args.record_mode,
                run_id=run_id,
                epoch=epoch,
                length=length,
                odd_steps=odd_steps,
                multiplier=args.multiplier,
                sample=sample,
                sample_index=sample_index,
                denominator_bits=denominator.bit_length,
                denominator_log2=denominator_log2,
                record=record,
                rho_status="full_and_modular" if include_full_rho else "modular_exact_gcd",
                full_rho_bits=None if record.full_rho is None else record.full_rho.bit_length(),
                precision_bits=args.precision_bits,
                elapsed_seconds=monotonic() - started,
            )
            if row is not None:
                append_jsonl(jsonl_path, row)
                rows_written += 1
            best_q0_bits = (
                record.q0_bits if best_q0_bits is None or float(record.q0_bits) < float(best_q0_bits) else best_q0_bits
            )
            if records_written % args.checkpoint_records == 0 or row is not None:
                snapshot = aggregate_snapshot(
                    run_id=run_id,
                    epoch=epoch,
                    length=length,
                    odd_steps=odd_steps,
                    multiplier=args.multiplier,
                    records_scanned=records_written,
                    rows_written=rows_written,
                    elapsed_seconds=monotonic() - started,
                    aggregate=aggregate,
                )
                append_jsonl(aggregate_path, snapshot)
                write_json(
                    checkpoint_path,
                    {
                        "run_id": run_id,
                        "updated_utc": utc_stamp(),
                        "epoch": epoch,
                        "row": [length, odd_steps],
                        "multiplier": args.multiplier,
                        "records_scanned": records_written,
                        "rows_written": rows_written,
                        "last_sample_index": sample_index,
                        "last_family": family,
                        "best_q0_bits": best_q0_bits,
                        "record_mode": args.record_mode,
                        "aggregate": aggregate,
                        "aggregate_jsonl_path": str(aggregate_path),
                        "jsonl_path": str(jsonl_path),
                        "summary_path": str(summary_path),
                    },
                )
                write_summary(
                    summary_path,
                    run_id=run_id,
                    jsonl_path=jsonl_path,
                    aggregate_path=aggregate_path,
                    checkpoint_path=checkpoint_path,
                    script_path=script_path,
                    records_written=records_written,
                    rows_written=rows_written,
                    best_q0_bits=best_q0_bits,
                )
            now = monotonic()
            if now - last_heartbeat >= args.heartbeat_seconds:
                print(
                    "[heartbeat] "
                    f"elapsed={now - started:.1f}s scanned={records_written} written={rows_written} "
                    f"sample={sample_index} family={family} q0_bits={record.q0_bits}",
                    flush=True,
                )
                last_heartbeat = now
        sample_index += 1

    final_snapshot = aggregate_snapshot(
        run_id=run_id,
        epoch=epoch,
        length=length,
        odd_steps=odd_steps,
        multiplier=args.multiplier,
        records_scanned=records_written,
        rows_written=rows_written,
        elapsed_seconds=monotonic() - started,
        aggregate=aggregate,
    )
    append_jsonl(aggregate_path, final_snapshot)
    write_json(
        checkpoint_path,
        {
            "run_id": run_id,
            "updated_utc": utc_stamp(),
            "epoch": epoch,
            "row": [length, odd_steps],
            "multiplier": args.multiplier,
            "records_scanned": records_written,
            "rows_written": rows_written,
            "last_sample_index": sample_index - 1,
            "best_q0_bits": best_q0_bits,
            "record_mode": args.record_mode,
            "aggregate": aggregate,
            "aggregate_jsonl_path": str(aggregate_path),
            "jsonl_path": str(jsonl_path),
            "summary_path": str(summary_path),
        },
    )
    print(f"[done] scanned={records_written} written={rows_written} jsonl={jsonl_path}", flush=True)


def validate_row_args(args: argparse.Namespace) -> None:
    """Validate row and epoch CLI arguments."""
    if args.epoch is not None and args.epoch not in EPOCH_LENGTHS:
        raise SystemExit(f"--epoch must be one of: {', '.join(EPOCH_LENGTHS)}")
    if args.length is not None and args.length <= 0:
        raise SystemExit("--length must be positive")
    if args.odd_steps is not None and args.odd_steps < 0:
        raise SystemExit("--odd-steps must be non-negative")
    if args.multiplier <= 1 or args.multiplier % 2 == 0:
        raise SystemExit("--multiplier must be an odd integer greater than 1")


def validate_sampling_args(args: argparse.Namespace) -> None:
    """Validate sampler CLI arguments."""
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if not args.family:
        raise SystemExit("at least one --family is required")
    if args.exchanges < 0:
        raise SystemExit("--exchanges must be non-negative")
    if args.exchange_radius <= 0:
        raise SystemExit("--exchange-radius must be positive")
    if args.defect_size < 0:
        raise SystemExit("--defect-size must be non-negative")
    if args.band_width is not None and args.band_width <= 0:
        raise SystemExit("--band-width must be positive")
    if args.suffix_length is not None and args.suffix_length <= 0:
        raise SystemExit("--suffix-length must be positive")


def validate_output_args(args: argparse.Namespace) -> None:
    """Validate output/precision CLI arguments."""
    if args.precision_bits <= 0:
        raise SystemExit("--precision-bits must be positive")
    if args.heartbeat_seconds <= 0:
        raise SystemExit("--heartbeat-seconds must be positive")
    if args.checkpoint_records <= 0:
        raise SystemExit("--checkpoint-records must be positive")
    if args.max_seconds is not None and args.max_seconds <= 0:
        raise SystemExit("--max-seconds must be positive")
    if args.record_mode not in RECORD_MODES:
        raise SystemExit(f"--record-mode must be one of: {', '.join(sorted(RECORD_MODES))}")


def validate_args(args: argparse.Namespace) -> None:
    """Validate CLI arguments."""
    validate_row_args(args)
    validate_sampling_args(args)
    validate_output_args(args)


def main() -> None:
    """Run CLI."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--epoch", choices=tuple(EPOCH_LENGTHS))
    parser.add_argument("--length", type=int)
    parser.add_argument("--odd-steps", type=int)
    parser.add_argument("--multiplier", type=int, default=3)
    parser.add_argument("--family", action="append")
    parser.add_argument("--samples", type=int, default=1)
    parser.add_argument("--seed", type=int, default=20260712)
    parser.add_argument("--exchanges", type=int, default=4)
    parser.add_argument("--exchange-radius", type=int, default=8)
    parser.add_argument("--defect-size", type=int, default=64)
    parser.add_argument("--band-width", type=int)
    parser.add_argument("--suffix-length", type=int)
    parser.add_argument("--precision-bits", type=int, default=256)
    parser.add_argument("--include-full-rho", action="store_true")
    parser.add_argument("--full-rho-max-length", type=int, default=20_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=5.0)
    parser.add_argument("--checkpoint-records", type=int, default=25)
    parser.add_argument("--max-seconds", type=float)
    parser.add_argument("--record-mode", choices=tuple(sorted(RECORD_MODES)), default="full")
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    args = parser.parse_args()
    if args.family is None:
        args.family = ["balanced"]
    validate_args(args)
    stream_probe(args)


if __name__ == "__main__":
    main()
