#!/usr/bin/env python3
"""Audit exact temporal attainable defects against interval relaxations."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence, TextIO

PROFILE_IDENTITY = (
    "eb9c1fbf97eb94809402350a828f2137c43d7552ca732270f3bf838e756835d9",
    216_246,
)
SCHEMA_VERSION = 1


@dataclass(frozen=True)
class FareyRow:
    n: int
    u: int
    up_n: int
    up_u: int
    low_n: int
    low_u: int

    @property
    def z(self) -> int:
        return self.n - self.u

    @property
    def determinant(self) -> int:
        return 2**self.n - 3**self.u

    @property
    def seam_heights(self) -> range:
        return range(self.up_n - self.up_u)


ROWS = (
    FareyRow(5, 3, 2, 1, 3, 2),
    FareyRow(8, 5, 5, 3, 3, 2),
)


@dataclass
class ChannelValue:
    count: int
    gaps: tuple[int, ...]
    heights: tuple[int, ...]
    word: str


@dataclass(frozen=True)
class OutputPaths:
    channels: Path
    targets: Path
    witnesses: Path
    rows: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.channels,
            self.targets,
            self.witnesses,
            self.rows,
            self.events,
            self.checkpoint,
            self.summary,
        )


def output_paths(prefix: Path) -> OutputPaths:
    """Return the fixed output paths for one run."""
    return OutputPaths(
        channels=prefix.with_name(prefix.name + "-channels.jsonl"),
        targets=prefix.with_name(prefix.name + "-targets.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def file_identity(path: Path) -> tuple[str, int]:
    """Return SHA-256 and physical line count."""
    digest = hashlib.sha256()
    lines = 0
    with path.open("rb") as handle:
        for line in handle:
            digest.update(line)
            lines += 1
    return digest.hexdigest(), lines


def mechanical_increments(u: int, z: int) -> tuple[int, ...]:
    """Return the lower-mechanical increment word."""
    return tuple(((j + 1) * z) // u - (j * z) // u for j in range(u))


def word_from_gaps(gaps: Sequence[int]) -> str:
    """Return the physical block word ``product_j (1,0^g_j)``."""
    return "".join("1" + "0" * gap for gap in gaps)


def numerator(word: str) -> int:
    """Evaluate the canonical affine numerator of a binary word."""
    ones_after = word.count("1")
    total = 0
    for index, bit in enumerate(word):
        if bit == "1":
            ones_after -= 1
            total += 2**index * 3**ones_after
        elif bit != "0":
            raise ValueError("word is not binary")
    return total


def enumerate_segment(
    increments: Sequence[int],
    *,
    start_height: int,
    end_height: int,
) -> dict[int, ChannelValue]:
    """Enumerate one exact legal segment channel with fixed endpoints."""
    if start_height < 0 or end_height < 0:
        raise ValueError("segment heights must be nonnegative")
    values: dict[int, ChannelValue] = {}

    def visit(
        index: int,
        height: int,
        rho: int,
        length: int,
        gaps: tuple[int, ...],
        heights: tuple[int, ...],
    ) -> None:
        if index == len(increments):
            if height != end_height:
                return
            word = word_from_gaps(gaps)
            if len(word) != length or numerator(word) != rho:
                raise ArithmeticError("direct segment numerator check failed")
            prior = values.get(rho)
            if prior is None:
                values[rho] = ChannelValue(1, gaps, heights, word)
            else:
                prior.count += 1
            return
        upper = height + int(increments[index])
        for next_height in range(upper + 1):
            gap = upper - next_height
            visit(
                index + 1,
                next_height,
                3 * rho + 2**length,
                length + gap + 1,
                (*gaps, gap),
                (*heights, next_height),
            )

    visit(0, start_height, 0, 0, (), (start_height,))
    return values


def integer_box_zero(
    left_range: tuple[int, int],
    right_range: tuple[int, int],
    left_weight: int,
    right_weight: int,
) -> tuple[int, int] | None:
    """Return one integer-box solution of ``w1*d1+w2*d2=0`` if present."""
    if math.gcd(left_weight, right_weight) != 1:
        raise ArithmeticError("temporal composition weights are not coprime")

    def ceil_div(value: int, divisor: int) -> int:
        return -((-value) // divisor)

    lower = max(
        ceil_div(left_range[0], right_weight),
        ceil_div(-right_range[1], left_weight),
    )
    upper = min(
        left_range[1] // right_weight,
        (-right_range[0]) // left_weight,
    )
    if lower > upper:
        return None
    parameter = min(max(0, lower), upper)
    return right_weight * parameter, -left_weight * parameter


def _write_json_line(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _checkpoint(
    path: Path,
    *,
    status: str,
    rows_complete: int,
    channels: int,
    targets: int,
    witnesses: int,
    command: str,
    session_name: str,
) -> None:
    _write_json_atomic(
        path,
        {
            "schema_version": SCHEMA_VERSION,
            "status": status,
            "rows_complete": rows_complete,
            "channel_records": channels,
            "targets": targets,
            "witnesses": witnesses,
            "command": command,
            "session_name": session_name,
            "updated_at": time.time(),
        },
    )


def _validate_row(row: FareyRow) -> None:
    if (row.up_n + row.low_n, row.up_u + row.low_u) != (row.n, row.u):
        raise ArithmeticError("Farey parents do not sum to child")
    if row.up_n * row.low_u - row.low_n * row.up_u != 1:
        raise ArithmeticError("Farey parent determinant is not one")
    if not (row.up_n / row.up_u > math.log2(3) > row.low_n / row.low_u):
        raise ArithmeticError("Farey parents do not have opposite error signs")
    if row.determinant <= 1 or math.gcd(row.n, row.u) != 1:
        raise ArithmeticError("child is not a positive coprime row")


def _load_pinned_bridges(path: Path) -> dict[tuple[int, int], set[tuple[int, ...]]]:
    expected_rows = {(row.n, row.u) for row in ROWS}
    result = {key: set() for key in expected_rows}
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {"n", "u", "z", "denominator", "bridge"}
        if not required <= set(reader.fieldnames or ()):
            raise ValueError("profile input schema mismatch")
        for record in reader:
            key = (int(record["n"]), int(record["u"]))
            if key not in result:
                continue
            n, u = key
            if int(record["z"]) != n - u or int(record["denominator"]) != 2**n - 3**u:
                raise ArithmeticError("pinned profile row metadata mismatch")
            result[key].add(tuple(int(value) for value in json.loads(record["bridge"])))
    expected_counts = {(5, 3): 2, (8, 5): 7}
    for key, count in expected_counts.items():
        if len(result[key]) != count:
            raise ArithmeticError("pinned profile count mismatch")
    return result


def _channel_record(
    *,
    row: FareyRow,
    block: str,
    start: int,
    end: int,
    h_minus: int,
    h_plus: int,
    rho: int,
    value: ChannelValue,
) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "n": row.n,
        "u": row.u,
        "D": row.determinant,
        "block": block,
        "start": start,
        "end": end,
        "h_minus": h_minus,
        "h_plus": h_plus,
        "rho": rho,
        "path_count": value.count,
        "gaps": value.gaps,
        "heights": value.heights,
        "word": value.word,
    }


def _nearest_pair(
    left: dict[int, ChannelValue],
    right: dict[int, ChannelValue],
    *,
    x: int,
    left_determinant: int,
    right_determinant: int,
    left_weight: int,
    right_weight: int,
) -> dict[str, object]:
    best: tuple[int, int, int] | None = None
    for left_rho in left:
        left_defect = left_rho - x * left_determinant
        for right_rho in right:
            right_defect = right_rho - x * right_determinant
            combined = left_weight * left_defect + right_weight * right_defect
            candidate = (abs(combined), left_rho, right_rho)
            if best is None or candidate < best:
                best = candidate
    if best is None:
        raise ArithmeticError("empty exact channel")
    _, left_rho, right_rho = best
    left_defect = left_rho - x * left_determinant
    right_defect = right_rho - x * right_determinant
    return {
        "left_rho": left_rho,
        "right_rho": right_rho,
        "left_defect": left_defect,
        "right_defect": right_defect,
        "combined_defect": left_weight * left_defect + right_weight * right_defect,
        "left_word": left[left_rho].word,
        "right_word": right[right_rho].word,
    }


def _write_csv(path: Path, rows: Sequence[dict[str, object]]) -> None:
    if not rows:
        raise ArithmeticError(f"no rows for {path}")
    with path.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _summary_text(
    *,
    status: str,
    profiles_path: Path,
    paths: OutputPaths,
    rows_complete: int,
    channels: int,
    targets: int,
    witnesses: int,
    command: str,
    session_name: str,
) -> str:
    return f"""# XRS Attainable-Defect 01 — Operational Manifest

Status: {status}

## Exact Domain

- Farey child rows: {rows_complete}/2
- normalized legal profiles: 9
- complete channel records: {channels}
- positive integer target states: {targets}
- relaxation witnesses: {witnesses}

## Input

- `{profiles_path}` — SHA-256 `{PROFILE_IDENTITY[0]}`, {PROFILE_IDENTITY[1]} physical lines

## Execution

- session: `{session_name}`
- command: `{command}`

## Artifacts

- exact channels: `{paths.channels}`
- target classifications: `{paths.targets}`
- first-interface witnesses: `{paths.witnesses}`
- row totals: `{paths.rows}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`

## Scope

This is an exact finite relaxation audit on two XRS-R13 temporal seams. It
does not cover a non-temporal Farey seam, a larger row, or cycle exclusion.
"""


def _analyze_row(  # noqa: C901
    row: FareyRow,
    *,
    pinned: set[tuple[int, ...]],
    channel_handle: TextIO,
    witness_handle: TextIO,
) -> tuple[list[dict[str, object]], dict[str, object], int, int]:
    _validate_row(row)
    increments = mechanical_increments(row.u, row.z)
    full = enumerate_segment(increments, start_height=0, end_height=0)
    if any(len(value.word) != row.n or value.word.count("1") != row.u for value in full.values()):
        raise ArithmeticError("full channel word type mismatch")
    full_bridges = {value.heights for value in full.values()}
    if full_bridges != pinned:
        raise ArithmeticError("direct legal profiles do not reconcile with pinned stream")

    channel_records = 0
    for rho, value in sorted(full.items()):
        _write_json_line(
            channel_handle,
            _channel_record(
                row=row,
                block="full",
                start=0,
                end=row.u,
                h_minus=0,
                h_plus=0,
                rho=rho,
                value=value,
            ),
        )
        channel_records += 1

    seam_channels: dict[int, tuple[dict[int, ChannelValue], dict[int, ChannelValue]]] = {}
    composed_counts: dict[int, int] = {}
    for seam_height in row.seam_heights:
        left = enumerate_segment(
            increments[: row.up_u],
            start_height=0,
            end_height=seam_height,
        )
        right = enumerate_segment(
            increments[row.up_u :],
            start_height=seam_height,
            end_height=0,
        )
        if not left or not right:
            raise ArithmeticError("typed seam channel is empty")
        left_n = row.up_n - 1 - seam_height
        right_n = row.low_n + 1 + seam_height
        if any(len(value.word) != left_n for value in left.values()) or any(
            len(value.word) != right_n for value in right.values()
        ):
            raise ArithmeticError("temporal block length identity failed")
        if 3**row.low_u * (2**left_n - 3**row.up_u) + 2**left_n * (2**right_n - 3**row.low_u) != row.determinant:
            raise ArithmeticError("temporal determinant composition failed")
        seam_channels[seam_height] = (left, right)
        for block, start, end, h_minus, h_plus, values in (
            ("prefix", 0, row.up_u, 0, seam_height, left),
            ("suffix", row.up_u, row.u, seam_height, 0, right),
        ):
            for rho, value in sorted(values.items()):
                _write_json_line(
                    channel_handle,
                    _channel_record(
                        row=row,
                        block=block,
                        start=start,
                        end=end,
                        h_minus=h_minus,
                        h_plus=h_plus,
                        rho=rho,
                        value=value,
                    ),
                )
                channel_records += 1
        right_weight = 2**left_n
        left_weight = 3**row.low_u
        for left_rho, left_value in left.items():
            for right_rho, right_value in right.items():
                combined = left_weight * left_rho + right_weight * right_rho
                composed_counts[combined] = composed_counts.get(combined, 0) + (left_value.count * right_value.count)
    full_counts = {rho: value.count for rho, value in full.items()}
    if composed_counts != full_counts:
        raise ArithmeticError("XRS-R19 exact channel composition failed")

    minimum_rho = min(full)
    maximum_rho = max(full)
    x_min = max(1, (minimum_rho + row.determinant - 1) // row.determinant)
    x_max = maximum_rho // row.determinant
    target_rows: list[dict[str, object]] = []
    witness_count = 0
    false_integer = 0
    false_real = 0
    false_collapsed = 0
    exact_zeros = 0
    for x in range(x_min, x_max + 1):
        exact_zero = x * row.determinant in full
        exact_zeros += int(exact_zero)
        typed_integer = False
        typed_real = False
        interval_rows = []
        for seam_height, (left, right) in seam_channels.items():
            left_n = row.up_n - 1 - seam_height
            right_n = row.low_n + 1 + seam_height
            left_d = 2**left_n - 3**row.up_u
            right_d = 2**right_n - 3**row.low_u
            left_weight = 3**row.low_u
            right_weight = 2**left_n
            left_defects = tuple(rho - x * left_d for rho in left)
            right_defects = tuple(rho - x * right_d for rho in right)
            left_range = (min(left_defects), max(left_defects))
            right_range = (min(right_defects), max(right_defects))
            combined_range = (
                left_weight * left_range[0] + right_weight * right_range[0],
                left_weight * left_range[1] + right_weight * right_range[1],
            )
            box_solution = integer_box_zero(left_range, right_range, left_weight, right_weight)
            real_zero = combined_range[0] <= 0 <= combined_range[1]
            typed_integer |= box_solution is not None
            typed_real |= real_zero
            interval_rows.append((seam_height, combined_range))
            if not exact_zero and (box_solution is not None or real_zero):
                nearest = _nearest_pair(
                    left,
                    right,
                    x=x,
                    left_determinant=left_d,
                    right_determinant=right_d,
                    left_weight=left_weight,
                    right_weight=right_weight,
                )
                witness = {
                    "schema_version": SCHEMA_VERSION,
                    "n": row.n,
                    "u": row.u,
                    "D": row.determinant,
                    "x": x,
                    "seam_height": seam_height,
                    "left_block": [0, row.up_u],
                    "right_block": [row.up_u, row.u],
                    "left_weight": left_weight,
                    "right_weight": right_weight,
                    "left_defect_range": left_range,
                    "right_defect_range": right_range,
                    "combined_range": combined_range,
                    "integer_box_zero": int(box_solution is not None),
                    "real_interval_zero": int(real_zero),
                    "nearest_exact": nearest,
                }
                if box_solution is not None:
                    witness["box_defects"] = box_solution
                if real_zero and combined_range[0] != combined_range[1]:
                    witness["real_interpolation"] = {
                        "numerator": -combined_range[0],
                        "denominator": combined_range[1] - combined_range[0],
                    }
                _write_json_line(witness_handle, witness)
                witness_count += 1
        collapsed_range = (
            min(item[1][0] for item in interval_rows),
            max(item[1][1] for item in interval_rows),
        )
        collapsed_zero = collapsed_range[0] <= 0 <= collapsed_range[1]
        false_integer += int(typed_integer and not exact_zero)
        false_real += int(typed_real and not exact_zero)
        collapse_only = collapsed_zero and not typed_real and not exact_zero
        false_collapsed += int(collapse_only)
        if collapse_only:
            lower_height, lower_range = min(interval_rows, key=lambda item: item[1][0])
            upper_height, upper_range = max(interval_rows, key=lambda item: item[1][1])
            _write_json_line(
                witness_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": row.n,
                    "u": row.u,
                    "D": row.determinant,
                    "x": x,
                    "seam_collapse_only": 1,
                    "collapsed_range": collapsed_range,
                    "lower_height": lower_height,
                    "lower_range": lower_range,
                    "upper_height": upper_height,
                    "upper_range": upper_range,
                },
            )
            witness_count += 1
        target_rows.append(
            {
                "schema_version": SCHEMA_VERSION,
                "n": row.n,
                "u": row.u,
                "D": row.determinant,
                "x": x,
                "exact_zero": int(exact_zero),
                "typed_integer_box_zero": int(typed_integer),
                "typed_real_interval_zero": int(typed_real),
                "collapsed_real_interval_zero": int(collapsed_zero),
                "false_integer_box_zero": int(typed_integer and not exact_zero),
                "false_real_interval_zero": int(typed_real and not exact_zero),
                "false_seam_collapse_zero": int(collapse_only),
            }
        )

    row_record = {
        "schema_version": SCHEMA_VERSION,
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "D": row.determinant,
        "up_n": row.up_n,
        "up_u": row.up_u,
        "low_n": row.low_n,
        "low_u": row.low_u,
        "seam_heights": json.dumps(list(row.seam_heights), separators=(",", ":")),
        "profiles": sum(value.count for value in full.values()),
        "distinct_full_numerators": len(full),
        "target_states": len(target_rows),
        "exact_zeros": exact_zeros,
        "false_integer_box_zeros": false_integer,
        "false_real_interval_zeros": false_real,
        "false_seam_collapse_zeros": false_collapsed,
        "channel_records": channel_records,
        "witnesses": witness_count,
    }
    return target_rows, row_record, channel_records, witness_count


def run_probe(
    *,
    profiles_path: Path,
    output_prefix: Path,
    session_name: str,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the exact two-row temporal/Farey relaxation audit."""
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    if file_identity(profiles_path) != PROFILE_IDENTITY:
        raise ArithmeticError("profile input identity mismatch")
    pinned = _load_pinned_bridges(profiles_path)
    row_records = []
    target_records = []
    channel_count = 0
    witness_count = 0
    status = "running"
    with (
        paths.channels.open("x", encoding="utf-8") as channel_handle,
        paths.witnesses.open("x", encoding="utf-8") as witness_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
    ):
        try:
            _write_json_line(event_handle, {"event": "start", "time": time.time(), "command": command})
            _checkpoint(
                paths.checkpoint,
                status=status,
                rows_complete=0,
                channels=0,
                targets=0,
                witnesses=0,
                command=command,
                session_name=session_name,
            )
            for index, row in enumerate(ROWS, start=1):
                targets, row_record, channels, witnesses = _analyze_row(
                    row,
                    pinned=pinned[(row.n, row.u)],
                    channel_handle=channel_handle,
                    witness_handle=witness_handle,
                )
                target_records.extend(targets)
                row_records.append(row_record)
                channel_count += channels
                witness_count += witnesses
                _write_json_line(
                    event_handle,
                    {"event": "row_complete", "time": time.time(), **row_record},
                )
                _checkpoint(
                    paths.checkpoint,
                    status=status,
                    rows_complete=index,
                    channels=channel_count,
                    targets=len(target_records),
                    witnesses=witness_count,
                    command=command,
                    session_name=session_name,
                )
                print(
                    f"[row-complete] row=({row.n},{row.u}) profiles={row_record['profiles']} "
                    f"targets={row_record['target_states']} witnesses={witnesses}",
                    file=out,
                    flush=True,
                )
            _write_csv(paths.targets, target_records)
            _write_csv(paths.rows, row_records)
            status = "complete"
            _write_json_line(
                event_handle,
                {
                    "event": "complete",
                    "time": time.time(),
                    "rows": len(row_records),
                    "targets": len(target_records),
                    "witnesses": witness_count,
                },
            )
            _checkpoint(
                paths.checkpoint,
                status=status,
                rows_complete=len(row_records),
                channels=channel_count,
                targets=len(target_records),
                witnesses=witness_count,
                command=command,
                session_name=session_name,
            )
        except BaseException as error:
            _write_json_line(event_handle, {"event": "failure", "time": time.time(), "error": repr(error)})
            _checkpoint(
                paths.checkpoint,
                status="failed",
                rows_complete=len(row_records),
                channels=channel_count,
                targets=len(target_records),
                witnesses=witness_count,
                command=command,
                session_name=session_name,
            )
            raise
    paths.summary.write_text(
        _summary_text(
            status=status,
            profiles_path=profiles_path,
            paths=paths,
            rows_complete=len(row_records),
            channels=channel_count,
            targets=len(target_records),
            witnesses=witness_count,
            command=command,
            session_name=session_name,
        ),
        encoding="utf-8",
    )
    print(
        f"[complete] rows={len(row_records)} channels={channel_count} "
        f"targets={len(target_records)} witnesses={witness_count}",
        file=out,
        flush=True,
    )
    return {
        "status": status,
        "rows": len(row_records),
        "channels": channel_count,
        "targets": len(target_records),
        "witnesses": witness_count,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profiles", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", default="xrs_attdef_01")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    run_probe(
        profiles_path=args.profiles,
        output_prefix=args.output_prefix,
        session_name=args.session_name,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
