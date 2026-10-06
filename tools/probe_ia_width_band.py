"""Exact moderate-row IA width-and-band diagnostic.

The probe reports arithmetic bands and unconditional bridge-support bounds. It
does not infer research priorities. Mechanical AB quantities are evaluated by
compressed Christoffel composition rather than explicit word expansion.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import asdict, dataclass
from decimal import Decimal, localcontext
from pathlib import Path
from typing import Iterable

from collatz.christoffel import mechanical_ab_numerator, minimum_eligible_singleton

VERIFIED_BASIN = 2**71

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


@dataclass(frozen=True)
class BandRecord:
    n: int
    u: int
    z: int
    denominator: int
    denominator_bits: int
    mechanical_numerator: int
    mechanical_numerator_bits: int
    singleton_phase: int
    singleton_weight: int
    singleton_loss: int
    residue: int
    epsilon_decimal: str
    lambda_minus_one_decimal: str
    m_a_decimal: str
    layer0_survivor_numeric: bool
    basin_row_closed_exact: bool
    width_numerator: int
    first_band_at_or_above_singleton: int
    maximum_band_above_basin: int
    bands_above_basin: int
    excluded_initial_bands_above_basin: int
    residue_window_empty_after_singleton_wall: bool
    full_width_closed_by_singleton_wall: bool
    support_cap_first_eligible_band: int
    support_cap_next_band: int
    support_cap_second_next_band: int


def ceil_div(numerator: int, denominator: int) -> int:
    """Return ``ceil(numerator / denominator)`` for a positive denominator."""
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    return -(-numerator // denominator)


def support_cap(loss: int, baseline: int) -> int:
    """Return the largest integer support allowed by ``s < 4 loss / B``."""
    if loss < 0:
        raise ValueError("loss must be nonnegative")
    if baseline <= 0:
        raise ValueError("baseline must be positive")
    return max(-1, ceil_div(4 * loss, baseline) - 1)


def row_record(n: int, u: int, *, precision: int = 80) -> BandRecord:
    """Return the exact width-and-band record for one IA AB-strip row."""
    if n <= 0 or u <= 0 or u >= n:
        raise ValueError("row must satisfy n > u > 0")
    z = n - u
    if not z <= u:
        raise ValueError("row is outside the binary-gap AB strip z <= u")

    denominator = 2**n - 3**u
    if denominator <= 0:
        raise ValueError("row must have positive denominator")

    mechanical_numerator = mechanical_ab_numerator(u, z)
    singleton = minimum_eligible_singleton(u, z)
    singleton_loss = singleton.loss
    modulus = 2 * denominator
    residue = (mechanical_numerator - denominator) % modulus
    first_band = max(0, ceil_div(singleton_loss - residue, modulus))

    width_numerator = max(0, mechanical_numerator - VERIFIED_BASIN * denominator)
    maximum_band = (width_numerator - residue) // modulus if width_numerator >= residue else -1
    bands_above_basin = maximum_band + 1
    excluded_bands = min(first_band, bands_above_basin)
    first_loss = residue + first_band * modulus
    baseline = 3 ** (u - 1)

    with localcontext() as context:
        context.prec = precision
        decimal_two = Decimal(2)
        decimal_three = Decimal(3)
        epsilon = Decimal(n) - Decimal(u) * (decimal_three.ln() / decimal_two.ln())
        layer0_threshold = Decimal(z) / Decimal(VERIFIED_BASIN)
        lambda_minus_one = Decimal(denominator) / (decimal_three**u)
        m_a = Decimal(mechanical_numerator) / Decimal(denominator)

    return BandRecord(
        n=n,
        u=u,
        z=z,
        denominator=denominator,
        denominator_bits=denominator.bit_length(),
        mechanical_numerator=mechanical_numerator,
        mechanical_numerator_bits=mechanical_numerator.bit_length(),
        singleton_phase=singleton.phase,
        singleton_weight=singleton.weight,
        singleton_loss=singleton_loss,
        residue=residue,
        epsilon_decimal=str(epsilon),
        lambda_minus_one_decimal=str(lambda_minus_one),
        m_a_decimal=str(m_a),
        layer0_survivor_numeric=epsilon <= layer0_threshold,
        basin_row_closed_exact=mechanical_numerator < VERIFIED_BASIN * denominator,
        width_numerator=width_numerator,
        first_band_at_or_above_singleton=first_band,
        maximum_band_above_basin=maximum_band,
        bands_above_basin=bands_above_basin,
        excluded_initial_bands_above_basin=excluded_bands,
        residue_window_empty_after_singleton_wall=maximum_band < first_band,
        full_width_closed_by_singleton_wall=singleton_loss > width_numerator,
        support_cap_first_eligible_band=support_cap(first_loss, baseline),
        support_cap_next_band=support_cap(first_loss + modulus, baseline),
        support_cap_second_next_band=support_cap(first_loss + 2 * modulus, baseline),
    )


def positive_ab_rows(max_n: int) -> Iterable[tuple[int, int]]:
    """Yield every positive-denominator binary-gap AB row through ``max_n``."""
    if max_n < 2:
        raise ValueError("max_n must be at least 2")
    for n in range(2, max_n + 1):
        for u in range((n + 1) // 2, n):
            if u >= 2 and 2**n > 3**u:
                yield n, u


def parse_rows(value: str) -> tuple[tuple[int, int], ...]:
    """Parse comma-separated ``n:u`` row pairs."""
    rows: list[tuple[int, int]] = []
    for item in value.split(","):
        n_text, separator, u_text = item.strip().partition(":")
        if not separator:
            raise ValueError(f"invalid row {item!r}; expected n:u")
        rows.append((int(n_text), int(u_text)))
    if not rows:
        raise ValueError("at least one row is required")
    return tuple(rows)


def write_checkpoint(
    path: Path,
    *,
    status: str,
    attempted: int,
    accepted: int,
    last_row: tuple[int, int] | None,
    started: float,
) -> None:
    """Persist current probe counters."""
    payload = {
        "status": status,
        "attempted": attempted,
        "accepted": accepted,
        "last_row": last_row,
        "elapsed_seconds": time.monotonic() - started,
    }
    path.write_text(json.dumps(payload, indent=2) + "\n")


def write_summary(path: Path, records: list[BandRecord], *, status: str) -> None:
    """Write a factual Markdown summary of the current records."""
    survivors = sum(record.layer0_survivor_numeric for record in records)
    basin_closed = sum(record.basin_row_closed_exact for record in records)
    singleton_closed = sum(record.full_width_closed_by_singleton_wall for record in records)
    residue_empty = sum(record.residue_window_empty_after_singleton_wall for record in records)
    maximum_excluded = max(
        (record.excluded_initial_bands_above_basin for record in records),
        default=0,
    )
    path.write_text(
        "\n".join(
            (
                "# IA Width-And-Band Diagnostic",
                "",
                f"Status: {status}",
                "",
                f"- rows recorded: `{len(records)}`",
                f"- numerical Layer 0 survivor rows: `{survivors}`",
                f"- rows exactly below the verified-basin AB ceiling: `{basin_closed}`",
                f"- rows full-width closed by the singleton wall: `{singleton_closed}`",
                f"- residue windows empty after the singleton wall: `{residue_empty}`",
                f"- maximum initial bands excluded within the basin window: `{maximum_excluded}`",
                "",
                "The CSV contains exact integer numerators, losses, residues, band counts,",
                "and support caps. Decimal epsilon and Layer 0 strip classification are",
                "reported numerically at 80-digit precision and are not interval certificates.",
                "This summary records computed outcomes only and makes no program recommendation.",
                "",
            )
        )
    )


def run(args: argparse.Namespace) -> None:
    """Run the streaming width-and-band diagnostic."""
    output_csv = Path(args.output_csv)
    checkpoint = Path(args.checkpoint)
    summary = Path(args.summary)
    for path in (output_csv, checkpoint, summary):
        path.parent.mkdir(parents=True, exist_ok=True)

    rows = parse_rows(args.rows) if args.rows else tuple(positive_ab_rows(args.max_n))
    started = time.monotonic()
    attempted = 0
    records: list[BandRecord] = []
    print(f"[width-band] rows={len(rows)} output={output_csv}", flush=True)

    with output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(BandRecord.__dataclass_fields__))
        writer.writeheader()
        handle.flush()
        write_checkpoint(
            checkpoint,
            status="running",
            attempted=0,
            accepted=0,
            last_row=None,
            started=started,
        )

        last_progress = started
        last_row = None
        try:
            for n, u in rows:
                attempted += 1
                last_row = (n, u)
                record = row_record(n, u)
                writer.writerow(asdict(record))
                handle.flush()
                records.append(record)
                write_checkpoint(
                    checkpoint,
                    status="running",
                    attempted=attempted,
                    accepted=len(records),
                    last_row=last_row,
                    started=started,
                )
                now = time.monotonic()
                if now - last_progress >= args.progress_seconds or attempted == len(rows):
                    print(
                        f"[width-band] attempted={attempted}/{len(rows)} row=({n},{u}) elapsed={now - started:.2f}s",
                        flush=True,
                    )
                    last_progress = now
        except BaseException:
            write_checkpoint(
                checkpoint,
                status="failed",
                attempted=attempted,
                accepted=len(records),
                last_row=last_row,
                started=started,
            )
            write_summary(summary, records, status="failed partial computation")
            print(
                f"[width-band] failed attempted={attempted} accepted={len(records)}",
                flush=True,
            )
            raise

    write_checkpoint(
        checkpoint,
        status="complete",
        attempted=attempted,
        accepted=len(records),
        last_row=rows[-1] if rows else None,
        started=started,
    )
    write_summary(summary, records, status="complete exact row computation")
    print(f"[width-band] complete rows={len(records)} summary={summary}", flush=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    domain = parser.add_mutually_exclusive_group(required=True)
    domain.add_argument("--max-n", type=int)
    domain.add_argument("--rows")
    parser.add_argument("--output-csv", required=True)
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--summary", required=True)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    return parser


if __name__ == "__main__":
    run(build_parser().parse_args())
