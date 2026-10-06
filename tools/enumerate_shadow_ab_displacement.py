"""Enumerate exact finite shadow–AB cyclic displacement profiles.

For each declared panel this tool independently enumerates every integer start
``1 <= x < 2**B`` whose first ``n`` shortcut-Collatz parity bits contain exactly
``u`` odd steps.  It reconstructs the exact suffix-multiplier minima, the AB
active wells, their normalized cyclic distance, and the suffix arc statistic.
An optional reference CSV can be supplied as a secondary field-by-field
cross-check; it is not an input to the enumerated population or statistics.

The audit streams matched rows and progress records to JSONL.  A completed run
writes one compact CSV and Markdown summary suitable for review and promotion.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import dataclass
from fractions import Fraction
from math import sqrt
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_low_entry_language_certificate import first_window_for_row


@dataclass(frozen=True)
class Panel:
    """One exact finite panel and an optional historical cross-check."""

    length: int
    odd_steps: int
    cap_bits: int
    suffix_stop_deficit: int
    min_arc_length: int
    reference_csv: Path | None = None

    @property
    def label(self) -> str:
        """Return a compact stable panel label."""
        return f"row{self.length}_{self.odd_steps}_B{self.cap_bits}_C{self.suffix_stop_deficit}"


@dataclass(frozen=True)
class AuditRow:
    """Recomputed quantities needed for the phase-transfer audit."""

    start: int
    shadow_positions: tuple[int, ...]
    ab_wells: tuple[int, ...]
    shadow_first_fraction: float
    ab_first_fraction: float
    shadow_to_ab_distance: float
    arc_sigma: float


SUMMARY_FIELDS = (
    "panel",
    "length",
    "odd_steps",
    "cap_bits",
    "suffix_start",
    "suffix_stop",
    "min_arc_length",
    "cohort",
    "arc_sigma_gate",
    "records",
    "theta_shadow_median",
    "theta_ab_first",
    "d_shadow_ab_median",
    "d_shadow_ab_min",
    "F_0_05_numerator",
    "F_0_10_numerator",
    "F_0_15_numerator",
)


def parse_panel(text: str) -> Panel:
    """Parse ``n,u,B,C,min_arc[,reference_csv]``."""
    parts = text.split(",", maxsplit=5)
    if len(parts) not in {5, 6}:
        raise argparse.ArgumentTypeError("panel must be n,u,B,C,min_arc[,reference_csv]")
    try:
        length, odd_steps, cap_bits, deficit, min_arc = map(int, parts[:5])
    except ValueError as error:
        raise argparse.ArgumentTypeError("first five panel fields must be integers") from error
    reference = Path(parts[5]) if len(parts) == 6 else None
    panel = Panel(length, odd_steps, cap_bits, deficit, min_arc, reference)
    if not 0 < odd_steps < length:
        raise argparse.ArgumentTypeError("panel must satisfy 0 < u < n")
    if not 0 < cap_bits < length:
        raise argparse.ArgumentTypeError("panel must satisfy 0 < B < n")
    if not 0 <= deficit < length - cap_bits:
        raise argparse.ArgumentTypeError("suffix interval must be nonempty")
    if min_arc <= 0:
        raise argparse.ArgumentTypeError("min_arc must be positive")
    return panel


def positions_text(values: tuple[int, ...]) -> str:
    """Return the raw-CSV representation of an index set."""
    return ",".join(str(value) for value in values)


def cyclic_distance(first: int, second: int, modulus: int) -> int:
    """Return the shortest cyclic distance between two indices."""
    gap = (first - second) % modulus
    return min(gap, modulus - gap)


def set_distance_fraction(first: tuple[int, ...], second: tuple[int, ...], modulus: int) -> float:
    """Return normalized cyclic distance between two nonempty index sets."""
    return min(cyclic_distance(a, b, modulus) for a in first for b in second) / modulus


def exact_shadow_positions(bits: tuple[int, ...], *, offset: int) -> tuple[int, ...]:
    """Return positions attaining the exact suffix-multiplier minimum."""
    value = Fraction(1)
    values = [value]
    for bit in bits:
        value *= Fraction(3, 2) if bit else Fraction(1, 2)
        values.append(value)
    floor = min(values)
    return tuple(offset + index for index, item in enumerate(values) if item == floor)


def max_arc_sigma(bits: tuple[int, ...], *, density: Fraction, min_length: int) -> float:
    """Recompute maximum sqrt-normalized arc discrepancy."""
    prefix = [0]
    for bit in bits:
        prefix.append(prefix[-1] + bit)
    best = 0.0
    for start in range(len(bits)):
        for stop in range(start + min_length, len(bits) + 1):
            width = stop - start
            ones = prefix[stop] - prefix[start]
            discrepancy = abs(Fraction(ones) - density * width)
            best = max(best, float(discrepancy) / sqrt(width))
    return best


def recompute_row(*, panel: Panel, start: int, word: tuple[int, ...], ab_wells: tuple[int, ...]) -> AuditRow:
    """Recompute every field used by the cyclic-position claim."""
    suffix_start = panel.cap_bits
    suffix_stop = panel.length - panel.suffix_stop_deficit
    suffix = word[suffix_start:suffix_stop]
    shadow_positions = exact_shadow_positions(suffix, offset=suffix_start)
    return AuditRow(
        start=start,
        shadow_positions=shadow_positions,
        ab_wells=ab_wells,
        shadow_first_fraction=shadow_positions[0] / panel.length,
        ab_first_fraction=ab_wells[0] / panel.length,
        shadow_to_ab_distance=set_distance_fraction(shadow_positions, ab_wells, panel.length),
        arc_sigma=max_arc_sigma(
            suffix,
            density=Fraction(panel.odd_steps, panel.length),
            min_length=panel.min_arc_length,
        ),
    )


def load_raw(path: Path) -> dict[int, dict[str, str]]:
    """Read a raw panel keyed by unique integer start."""
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    required = {
        "start",
        "shadow_positions",
        "ab_wells",
        "shadow_first_fraction",
        "ab_first_fraction",
        "shadow_to_ab_distance",
        "arc_sigma",
    }
    if not rows or not required <= rows[0].keys():
        missing = sorted(required - (rows[0].keys() if rows else set()))
        raise ValueError(f"{path}: missing required columns {missing}")
    keyed = {int(row["start"]): row for row in rows}
    if len(keyed) != len(rows):
        raise ValueError(f"{path}: duplicate starts")
    return keyed


def check_raw_row(panel: Panel, actual: AuditRow, expected: dict[str, str]) -> None:
    """Raise when a recomputed audit field differs from the raw record."""
    exact_fields = {
        "shadow_positions": positions_text(actual.shadow_positions),
        "ab_wells": positions_text(actual.ab_wells),
    }
    for field, value in exact_fields.items():
        if expected[field] != value:
            raise ValueError(
                f"{panel.label} start={actual.start}: {field} raw={expected[field]!r} recomputed={value!r}"
            )
    float_fields = {
        "shadow_first_fraction": actual.shadow_first_fraction,
        "ab_first_fraction": actual.ab_first_fraction,
        "shadow_to_ab_distance": actual.shadow_to_ab_distance,
        "arc_sigma": actual.arc_sigma,
    }
    for field, value in float_fields.items():
        raw_value = float(expected[field])
        if abs(raw_value - value) > 5e-13:
            raise ValueError(
                f"{panel.label} start={actual.start}: {field} raw={raw_value:.17g} recomputed={value:.17g}"
            )


def summary_row(
    panel: Panel,
    records: tuple[AuditRow, ...],
    *,
    cohort: str,
    sigma_gate: float | None,
) -> dict[str, object]:
    """Return one compact exact-panel cohort summary."""
    selected = records if sigma_gate is None else tuple(row for row in records if row.arc_sigma <= sigma_gate)
    if not selected:
        raise ValueError(f"{panel.label}: empty {cohort} cohort")
    distances = tuple(row.shadow_to_ab_distance for row in selected)
    return {
        "panel": panel.label,
        "length": panel.length,
        "odd_steps": panel.odd_steps,
        "cap_bits": panel.cap_bits,
        "suffix_start": panel.cap_bits,
        "suffix_stop": panel.length - panel.suffix_stop_deficit,
        "min_arc_length": panel.min_arc_length,
        "cohort": cohort,
        "arc_sigma_gate": "" if sigma_gate is None else f"{sigma_gate:.17g}",
        "records": len(selected),
        "theta_shadow_median": f"{median(row.shadow_first_fraction for row in selected):.17g}",
        "theta_ab_first": f"{selected[0].ab_first_fraction:.17g}",
        "d_shadow_ab_median": f"{median(distances):.17g}",
        "d_shadow_ab_min": f"{min(distances):.17g}",
        "F_0_05_numerator": sum(value < 0.05 for value in distances),
        "F_0_10_numerator": sum(value < 0.10 for value in distances),
        "F_0_15_numerator": sum(value < 0.15 for value in distances),
    }


def write_jsonl(handle, payload: dict[str, object]) -> None:
    """Append and flush one durable audit event."""
    handle.write(json.dumps(payload, sort_keys=True) + "\n")
    handle.flush()


def audit_panel(
    panel: Panel,
    *,
    checkpoint_handle,
    progress_every: int,
) -> tuple[AuditRow, ...]:
    """Exhaustively enumerate one panel and optionally check a reference."""
    reference = load_raw(panel.reference_csv) if panel.reference_csv is not None else None
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(panel.length, panel.odd_steps))
    ab_wells = ab_profile.active_wells
    scan_limit = (1 << panel.cap_bits) - 1
    records: list[AuditRow] = []
    started = time.monotonic()
    write_jsonl(
        checkpoint_handle,
        {
            "event": "panel_start",
            "panel": panel.label,
            "scan_limit": scan_limit,
            "reference_records": None if reference is None else len(reference),
        },
    )
    for start in range(1, scan_limit + 1):
        window = first_window_for_row(start, length=panel.length, odd_steps=panel.odd_steps)
        if window is not None:
            word, _terminal = window
            actual = recompute_row(panel=panel, start=start, word=word, ab_wells=ab_wells)
            if reference is not None:
                expected = reference.get(start)
                if expected is None:
                    raise ValueError(f"{panel.label}: matched start {start} absent from reference CSV")
                check_raw_row(panel, actual, expected)
            records.append(actual)
            write_jsonl(
                checkpoint_handle,
                {
                    "event": "match",
                    "panel": panel.label,
                    "start": start,
                    "shadow_positions": actual.shadow_positions,
                    "distance": actual.shadow_to_ab_distance,
                    "arc_sigma": actual.arc_sigma,
                },
            )
        if progress_every and start % progress_every == 0:
            elapsed = max(time.monotonic() - started, 1e-9)
            event = {
                "event": "progress",
                "panel": panel.label,
                "seen": start,
                "scan_limit": scan_limit,
                "matched": len(records),
                "elapsed_seconds": elapsed,
            }
            write_jsonl(checkpoint_handle, event)
            print(
                f"[audit {panel.label}] seen={start}/{scan_limit} matched={len(records)} rate={start / elapsed:.0f}/s",
                file=sys.stderr,
                flush=True,
            )
    actual_starts = {row.start for row in records}
    missing = [] if reference is None else sorted(reference.keys() - actual_starts)
    if missing:
        raise ValueError(f"{panel.label}: {len(missing)} reference starts did not match; first={missing[0]}")
    elapsed = time.monotonic() - started
    write_jsonl(
        checkpoint_handle,
        {
            "event": "panel_complete",
            "panel": panel.label,
            "seen": scan_limit,
            "matched": len(records),
            "elapsed_seconds": elapsed,
        },
    )
    print(
        f"[audit {panel.label}] complete matched={len(records)} elapsed={elapsed:.1f}s",
        file=sys.stderr,
        flush=True,
    )
    return tuple(records)


def write_summary_csv(path: Path, rows: list[dict[str, object]]) -> None:
    """Write the reviewed compact panel summary."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=SUMMARY_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def write_summary_markdown(
    path: Path,
    *,
    rows: list[dict[str, object]],
    checkpoint: Path,
    summary_csv: Path,
) -> None:
    """Write a factual multi-panel audit report."""
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Shadow-Minimum Cyclic-Position Audit",
        "",
        "Every panel was exhaustively enumerated directly over "
        "$1 \\leq x < 2^B$ with the declared row, cap, suffix, and gate.",
        "",
        "| panel | cohort | records | shadow median | AB well | distance median | distance min | $d<0.15$ |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| `{row['panel']}` | {row['cohort']} | {row['records']} | "
            f"{float(row['theta_shadow_median']):.3f} | "
            f"{float(row['theta_ab_first']):.3f} | "
            f"{float(row['d_shadow_ab_median']):.3f} | "
            f"{float(row['d_shadow_ab_min']):.3f} | "
            f"{row['F_0_15_numerator']} |"
        )
    lines.extend(
        [
            "",
            "Here ‘position’ means normalized cyclic index $j/n$, not $\\operatorname{frac}(\\log_2 P_j)$.",
            "",
            f"- Checkpoint: `{checkpoint.as_posix()}`",
            f"- Compact CSV: `{summary_csv.as_posix()}`",
            "",
        ]
    )
    path.write_text("\n".join(lines))


def main() -> None:
    """Run exhaustive field and completeness audits."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--panel", type=parse_panel, action="append", required=True)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--summary-csv", type=Path, required=True)
    parser.add_argument("--summary-md", type=Path, required=True)
    parser.add_argument("--sigma-gate", type=float, default=1.2)
    parser.add_argument("--progress-every", type=int, default=250_000)
    args = parser.parse_args()
    if args.progress_every <= 0:
        raise SystemExit("--progress-every must be positive")
    args.checkpoint.parent.mkdir(parents=True, exist_ok=True)
    summary_rows: list[dict[str, object]] = []
    with args.checkpoint.open("a") as checkpoint_handle:
        write_jsonl(
            checkpoint_handle,
            {
                "event": "run_start",
                "panels": [panel.label for panel in args.panel],
                "sigma_gate": args.sigma_gate,
            },
        )
        for panel in args.panel:
            records = audit_panel(
                panel,
                checkpoint_handle=checkpoint_handle,
                progress_every=args.progress_every,
            )
            summary_rows.append(summary_row(panel, records, cohort="all", sigma_gate=None))
            summary_rows.append(
                summary_row(
                    panel,
                    records,
                    cohort=f"arc_sigma <= {args.sigma_gate:g}",
                    sigma_gate=args.sigma_gate,
                )
            )
        write_jsonl(checkpoint_handle, {"event": "run_complete"})
    write_summary_csv(args.summary_csv, summary_rows)
    write_summary_markdown(
        args.summary_md,
        rows=summary_rows,
        checkpoint=args.checkpoint,
        summary_csv=args.summary_csv,
    )
    print(args.summary_csv, flush=True)
    print(args.summary_md, flush=True)


if __name__ == "__main__":
    main()
