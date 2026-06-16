"""Probe bit-level certificates for the closure entry barrier.

This avoids treating Hamming shells as coordinates.  Source families such as
H2 or random swaps are only generators of test words.  The recorded coordinate
is the triangular 2-adic parity-cylinder address:

    word -> residue bits l_0, ..., l_{n-1}

Low entry ``R < 2^B`` fails as soon as this address has a set bit at an index
``h >= B``.  A row-scale entry certificate with constant ``C`` is the stronger
condition ``h >= n - C``.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_closure_cocycle_local_response import (
    ProbeRecord,
    closure_roots,
    generated_records,
    min_positive_entry_root,
    rotate,
)
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class AddressCertificate:
    """Triangular residue-address certificate for one scored word."""

    record: ProbeRecord
    min_entry_root: int
    residue: int
    highest_set_bit: int
    integer_entry_deficit: int
    cap_obstruction_bit: int | None
    row_scale_certified: bool
    high_tail_weight: int
    high_tail_first_one: int | None
    high_tail_last_one: int | None


def parse_int_tuple(values: list[int] | None, default: tuple[int, ...]) -> tuple[int, ...]:
    """Return CLI integer tuple with defaults."""
    return tuple(values) if values is not None else default


def triangular_address_bits(word: tuple[int, ...]) -> tuple[int, ...]:
    """Return residue bits built by the triangular parity-cylinder recurrence."""
    residue = 0
    coefficient = 1
    additive = 0
    address_bits: list[int] = []
    for index, bit in enumerate(word):
        current_parity = ((coefficient * residue + additive) >> index) & 1
        lift_bit = (bit - current_parity) & 1
        address_bits.append(lift_bit)
        residue += lift_bit << index
        if bit:
            coefficient *= 3
            additive = 3 * additive + (1 << index)
    return tuple(address_bits)


def certificate_for_record(
    record: ProbeRecord,
    *,
    cap_bits: int,
    deficit_cap: int,
) -> AddressCertificate:
    """Return minimum-entry triangular-address certificate for a record."""
    roots = closure_roots(record.word)
    min_root = min_positive_entry_root(roots)
    if min_root is None:
        raise ValueError("word has no positive residue root")
    rooted_word = rotate(record.word, min_root.root)
    address_bits = triangular_address_bits(rooted_word)
    set_bits = tuple(index for index, bit in enumerate(address_bits) if bit)
    if not set_bits:
        raise ValueError("positive residue root has no set address bits")
    highest = set_bits[-1]
    high_tail = tuple(index for index in set_bits if index >= cap_bits)
    cap_obstruction = high_tail[-1] if high_tail else None
    return AddressCertificate(
        record=record,
        min_entry_root=min_root.root,
        residue=min_root.residue,
        highest_set_bit=highest,
        integer_entry_deficit=record.row[0] - highest,
        cap_obstruction_bit=cap_obstruction,
        row_scale_certified=highest >= record.row[0] - deficit_cap,
        high_tail_weight=len(high_tail),
        high_tail_first_one=None if not high_tail else high_tail[0],
        high_tail_last_one=None if not high_tail else high_tail[-1],
    )


def generated_certificates(
    rows: tuple[tuple[int, int], ...],
    *,
    cap_bits: int,
    deficit_cap: int,
    max_h2: int | None,
    swap_depths: tuple[int, ...],
    samples_per_depth: int,
    random_samples: int,
    seed: int,
    progress_every: int,
) -> tuple[AddressCertificate, ...]:
    """Generate entry records and attach triangular-address certificates."""
    certificates: list[AddressCertificate] = []
    for row in rows:
        records = generated_records(
            row,
            cap_bits=cap_bits,
            max_h2=max_h2,
            skip_h2=False,
            swap_depths=swap_depths,
            samples_per_depth=samples_per_depth,
            random_samples=random_samples,
            imported_sources=(),
            seed=seed,
            progress_every=progress_every,
        )
        certificates.extend(
            certificate_for_record(record, cap_bits=cap_bits, deficit_cap=deficit_cap)
            for record in records
        )
    return tuple(certificates)


def optional_int(value: int | None) -> str:
    """Format optional integer."""
    return "" if value is None else str(value)


def write_certificates(path: Path, certificates: tuple[AddressCertificate, ...]) -> None:
    """Write certificate records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "cap_bits",
        "group",
        "source",
        "floor_ratio",
        "green_loss_bits",
        "min_entry_root",
        "residue",
        "highest_set_bit",
        "integer_entry_deficit",
        "cap_obstruction_bit",
        "row_scale_certified",
        "high_tail_weight",
        "high_tail_first_one",
        "high_tail_last_one",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for item in certificates:
            record = item.record
            writer.writerow(
                (
                    record.row[0],
                    record.row[1],
                    record.cap_bits,
                    record.group,
                    record.source,
                    f"{record.floor_ratio:.17g}",
                    f"{record.green_loss_bits:.17g}",
                    item.min_entry_root,
                    item.residue,
                    item.highest_set_bit,
                    item.integer_entry_deficit,
                    optional_int(item.cap_obstruction_bit),
                    int(item.row_scale_certified),
                    item.high_tail_weight,
                    optional_int(item.high_tail_first_one),
                    optional_int(item.high_tail_last_one),
                )
            )


def print_summary(
    certificates: tuple[AddressCertificate, ...],
    *,
    floor_min: float,
    green_max: float,
) -> None:
    """Print compact certificate summary."""
    print("# Closure Entry Certificates")
    print()
    print(
        "| row | group | pass/total | certified | deficit top | "
        "tail weight q50/top | worst source |"
    )
    print("|---:|---|---:|---:|---:|---:|---|")
    keys = sorted({(item.record.row, item.record.group) for item in certificates})
    for row, group in keys:
        selected = tuple(
            item for item in certificates if item.record.row == row and item.record.group == group
        )
        passing = tuple(
            item
            for item in selected
            if item.record.floor_ratio >= floor_min and item.record.green_loss_bits <= green_max
        )
        if not passing:
            continue
        worst = max(
            passing,
            key=lambda item: (
                item.integer_entry_deficit,
                item.record.floor_ratio,
                -item.record.green_loss_bits,
            ),
        )
        weights = sorted(item.high_tail_weight for item in passing)
        midpoint = weights[round(0.5 * (len(weights) - 1))]
        print(
            f"| ({row[0]},{row[1]}) | `{group}` | {len(passing)}/{len(selected)} | "
            f"{sum(1 for item in passing if item.row_scale_certified)}/{len(passing)} | "
            f"{worst.integer_entry_deficit} | {midpoint}/{weights[-1]} | "
            f"`{worst.record.source}` |"
        )


def main() -> None:
    """Run the certificate probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--cap-bits", type=int, required=True)
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--max-h2", type=int)
    parser.add_argument("--swap-depth", action="append", type=int)
    parser.add_argument("--samples-per-depth", type=int, default=0)
    parser.add_argument("--random-samples", type=int, default=0)
    parser.add_argument("--floor-min", type=float, default=0.9)
    parser.add_argument("--green-max", type=float, default=1.0)
    parser.add_argument("--seed", type=int, default=20260616)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--record-csv", type=Path)
    args = parser.parse_args()

    certificates = generated_certificates(
        tuple(args.row),
        cap_bits=args.cap_bits,
        deficit_cap=args.deficit_cap,
        max_h2=args.max_h2,
        swap_depths=parse_int_tuple(args.swap_depth, ()),
        samples_per_depth=args.samples_per_depth,
        random_samples=args.random_samples,
        seed=args.seed,
        progress_every=args.progress_every,
    )
    print_summary(certificates, floor_min=args.floor_min, green_max=args.green_max)
    if args.record_csv is not None:
        write_certificates(args.record_csv, certificates)


if __name__ == "__main__":
    main()
