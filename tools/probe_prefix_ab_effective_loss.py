"""Compare trajectory effective no-drop windows against AB row ceilings."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from time import monotonic

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cyclic_rotations, rotate_parity_vector, uniform_ab_parity_vector
from collatz.prefix_ceiling import best_effective_ab_row_ceiling


@dataclass(frozen=True)
class LossRecord:
    """AB effective ceiling comparison for one trajectory window."""

    label: str
    start: int
    stop: int
    length: int
    odd_steps: int
    trajectory_ceiling: str
    ab_ceiling: str
    loss: str
    trajectory_over_ab: str
    loss_over_ab: str
    rotation_match: bool
    min_ab_hamming: int
    nearest_ab_shift: int
    word: str
    nearest_ab_word: str
    limiting_prefix_length: int
    limiting_prefix_word: str


def parse_word(text: str) -> tuple[int, ...]:
    """Parse a compact bit word."""
    if not text or any(character not in {"0", "1"} for character in text):
        raise ValueError("word must be a nonempty 0/1 string")
    return tuple(int(character) for character in text)


def fraction_text(value: Fraction) -> str:
    """Return stable fraction text."""
    return f"{value.numerator}/{value.denominator}"


def fixed_decimal(value: Fraction) -> str:
    """Return compact decimal text for ratios."""
    return f"{float(value):.17g}"


def hamming_distance(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    """Return Hamming distance between equal-length bit words."""
    if len(left) != len(right):
        raise ValueError("words must have equal length")
    return sum(a != b for a, b in zip(left, right, strict=True))


def nearest_ab_rotation(word: tuple[int, ...], odd_steps: int) -> tuple[int, tuple[int, ...], int]:
    """Return ``(distance, AB rotation, shift)`` nearest to ``word``."""
    ab_word = uniform_ab_parity_vector(len(word), odd_steps)
    best_distance: int | None = None
    best_word: tuple[int, ...] | None = None
    best_shift = 0
    for shift in range(len(word)):
        rotation = rotate_parity_vector(ab_word, shift)
        distance = hamming_distance(word, rotation)
        if best_distance is None or (distance, shift) < (best_distance, best_shift):
            best_distance = distance
            best_word = rotation
            best_shift = shift
    if best_distance is None or best_word is None:
        raise RuntimeError("no AB rotation found")
    return best_distance, best_word, best_shift


def build_loss_record(row: dict[str, str]) -> LossRecord | None:
    """Build one loss record from an effective-window CSV row."""
    if row["source"] != "effective_window_best":
        return None
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    trajectory_ceiling = Fraction(row["ceiling"])
    ab = best_effective_ab_row_ceiling(length, odd_steps, ending_zero_only=True)
    if ab is None:
        return None
    ab_ceiling = ab.ceiling.ceiling
    loss = ab_ceiling - trajectory_ceiling
    rotation_match = word in set(cyclic_rotations(uniform_ab_parity_vector(length, odd_steps)))
    min_distance, nearest_word, nearest_shift = nearest_ab_rotation(word, odd_steps)
    return LossRecord(
        label=row["label"],
        start=int(row["start"]),
        stop=int(row["stop"]),
        length=length,
        odd_steps=odd_steps,
        trajectory_ceiling=fraction_text(trajectory_ceiling),
        ab_ceiling=fraction_text(ab_ceiling),
        loss=fraction_text(loss),
        trajectory_over_ab=fixed_decimal(trajectory_ceiling / ab_ceiling),
        loss_over_ab=fixed_decimal(loss / ab_ceiling),
        rotation_match=rotation_match,
        min_ab_hamming=min_distance,
        nearest_ab_shift=nearest_shift,
        word=row["word"],
        nearest_ab_word="".join(str(bit) for bit in nearest_word),
        limiting_prefix_length=int(row["limiting_prefix_length"]),
        limiting_prefix_word=row["limiting_prefix_word"],
    )


def load_records(path: Path) -> list[LossRecord]:
    """Load effective-window records and compare to AB."""
    records: list[LossRecord] = []
    with path.open(newline="") as handle:
        for index, row in enumerate(csv.DictReader(handle), start=1):
            if index % 10 == 0:
                print(f"[load] rows_seen={index} records={len(records)}", flush=True)
            record = build_loss_record(row)
            if record is not None:
                print(
                    "[record] "
                    f"label={record.label} row=({record.length},{record.odd_steps}) "
                    f"traj_over_ab={record.trajectory_over_ab} "
                    f"hamming={record.min_ab_hamming}",
                    flush=True,
                )
                records.append(record)
    return records


def write_csv(path: Path, records: list[LossRecord]) -> None:
    """Write loss records to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = tuple(LossRecord.__dataclass_fields__)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for record in records:
            writer.writerow({field: getattr(record, field) for field in fields})


def write_summary(path: Path, *, input_path: Path, output_path: Path, records: list[LossRecord]) -> None:
    """Write a Markdown summary."""
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Prefix AB Effective-Loss Probe",
        "",
        "Status: completed",
        "",
        f"Input CSV: `{input_path}`",
        f"Output CSV: `{output_path}`",
        "",
        "## Records",
        "",
        "| label | row | window | traj / AB | loss / AB | min AB Hamming | rotation match |",
        "|---|---:|---:|---:|---:|---:|---|",
    ]
    for record in records:
        lines.append(
            f"| `{record.label}` | `({record.length},{record.odd_steps})` | "
            f"`[{record.start},{record.stop})` | {record.trajectory_over_ab} | "
            f"{record.loss_over_ab} | {record.min_ab_hamming} | "
            f"{'yes' if record.rotation_match else 'no'} |"
        )
    lines.extend(
        [
            "",
            "## Read",
            "",
            "The loss is `AB effective ceiling - trajectory effective ceiling` for the same row. "
            "`traj / AB` near 1 means the window is AB-extremal; smaller values measure a "
            "prefix/no-drop analogue of AB floor loss.",
            "",
        ]
    )
    path.write_text("\n".join(lines))


def build_parser() -> argparse.ArgumentParser:
    """Build CLI parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="prefix ceiling CSV")
    parser.add_argument("--output", type=Path, required=True, help="loss CSV output")
    parser.add_argument("--summary", type=Path, required=True, help="Markdown summary output")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the probe."""
    parser = build_parser()
    args = parser.parse_args(argv)
    started = monotonic()
    print(f"[start] input={args.input}", flush=True)
    records = load_records(args.input)
    write_csv(args.output, records)
    write_summary(args.summary, input_path=args.input, output_path=args.output, records=records)
    print(
        f"[done] records={len(records)} output={args.output} summary={args.summary} "
        f"elapsed={monotonic() - started:.2f}s",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
