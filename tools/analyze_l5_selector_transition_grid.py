"""Aggregate adversarial L5 selector-transition grid outputs."""

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from math import log2
from pathlib import Path
from statistics import median


@dataclass(frozen=True)
class GridRecord:
    """One active record from a cap-bit sweep."""

    cap_bits: int
    length: int
    odd_steps: int
    source: str
    p_index: int
    q_b: int
    alpha_p: int
    beta_p: int
    w_p: int
    selector_scope_status: str
    selector_hit: bool
    selector_certificate_status: str
    endpoint_floor_safe_all: bool | None
    true_min_source: str
    no_wrap_pass: bool | None
    h_q_count: int | None
    q_in_h: bool | None
    cap_endpoint_floor: int | None
    cap_endpoint_remainder: int | None
    cap_endpoint_floor_delta: int | None
    beta_high_block_mismatch: int | None
    beta_carry_nu: int | None
    beta_carry_delta_mod: int | None
    beta_corrected_pass: bool | None
    beta_below_prefix_q: bool | None
    prefix_q_mod_residue: int | None
    prefix_q_residue_matches_gap_beta: bool | None
    cap_phase_room_slack_bits: float | None

    @property
    def row(self) -> tuple[int, int]:
        return self.length, self.odd_steps

    @property
    def side(self) -> str:
        if self.q_b < self.alpha_p:
            return "left"
        if self.q_b > self.beta_p:
            return "right"
        return "inside"

    @property
    def signed_gap(self) -> int:
        """Distance from the right endpoint, positive on the safe right side."""

        return self.q_b - self.beta_p

    @property
    def left_gap(self) -> int:
        """Distance from the left endpoint, positive on the safe left side."""

        return self.alpha_p - self.q_b

    @property
    def abs_gap(self) -> int:
        if self.side == "left":
            return self.left_gap
        if self.side == "right":
            return self.signed_gap
        return 0

    @property
    def gap_over_width(self) -> float:
        return self.abs_gap / self.w_p if self.w_p else 0.0


def parse_optional_int(value: str | None) -> int | None:
    if value is None or value == "":
        return None
    return int(value)


def parse_optional_float(value: str | None) -> float | None:
    if value is None or value == "":
        return None
    return float(value)


def parse_optional_bool(value: str | None) -> bool | None:
    if value is None or value == "":
        return None
    return value == "1"


def quantiles(values: list[float]) -> str:
    if not values:
        return "-"
    ordered = sorted(values)
    return (
        f"min={ordered[0]:.6g}, med={median(ordered):.6g}, "
        f"max={ordered[-1]:.6g}"
    )


def bit_profile(values: list[int]) -> str:
    positives = [log2(value) for value in values if value > 0]
    return quantiles(positives)


def compact_counter(values: list[int | None], *, limit: int = 5) -> str:
    if not values:
        return "-"
    counts = Counter(values)
    parts: list[str] = []
    for value, count in counts.most_common(limit):
        if value is None:
            label = "None"
        elif value == 0:
            label = "0"
        else:
            label = f"2^{log2(abs(value)):.2f}"
        parts.append(f"{label}:{count}")
    return ", ".join(parts)


def parse_record(path: Path, cap_bits: int, row: dict[str, str]) -> GridRecord:
    return GridRecord(
        cap_bits=cap_bits,
        length=int(row["length"]),
        odd_steps=int(row["odd_steps"]),
        source=row["source"],
        p_index=int(row.get("p_index") or row["active_interval_index"]),
        q_b=int(row.get("Q_b") or row["prefix_base_q"]),
        alpha_p=int(row.get("alpha_p") or row["active_interval_first"]),
        beta_p=int(row.get("beta_p") or row["active_interval_last"]),
        w_p=int(row.get("W_p") or row["active_interval_width"]),
        selector_scope_status=row.get("selector_scope_status", ""),
        selector_hit=parse_optional_bool(row.get("selector_hit")) is True,
        selector_certificate_status=row.get("selector_certificate_status", ""),
        endpoint_floor_safe_all=parse_optional_bool(row.get("endpoint_floor_safe_all")),
        true_min_source=row.get("upper_endpoint_true_min_source", row.get("true_min_source", "")),
        no_wrap_pass=parse_optional_bool(row.get("cap_singleton_range_pass", row.get("no_wrap_pass"))),
        h_q_count=parse_optional_int(row.get("cap_harmful_q_count", row.get("h_q_count"))),
        q_in_h=parse_optional_bool(row.get("prefix_q_in_harmful_middle", row.get("Q_b_in_H"))),
        cap_endpoint_floor=parse_optional_int(row.get("cap_endpoint_floor")),
        cap_endpoint_remainder=parse_optional_int(row.get("cap_endpoint_remainder")),
        cap_endpoint_floor_delta=parse_optional_int(row.get("cap_endpoint_floor_delta")),
        beta_high_block_mismatch=parse_optional_int(row.get("beta_high_block_mismatch")),
        beta_carry_nu=parse_optional_int(row.get("beta_carry_nu")),
        beta_carry_delta_mod=parse_optional_int(row.get("beta_carry_delta_mod")),
        beta_corrected_pass=parse_optional_bool(row.get("beta_corrected_high_block_formula_pass")),
        beta_below_prefix_q=parse_optional_bool(row.get("beta_corrected_below_prefix_q")),
        prefix_q_mod_residue=parse_optional_int(row.get("prefix_q_mod_residue")),
        prefix_q_residue_matches_gap_beta=parse_optional_bool(row.get("prefix_q_residue_matches_gap_beta")),
        cap_phase_room_slack_bits=parse_optional_float(row.get("cap_phase_room_slack_bits")),
    )


def read_records(pattern: str) -> list[GridRecord]:
    records: list[GridRecord] = []
    for path in sorted(Path().glob(pattern)):
        stem = path.name
        try:
            cap_bits = int(stem.split("_B", 1)[1].split("_", 1)[0])
        except (IndexError, ValueError) as exc:
            raise ValueError(f"could not parse cap bits from {path}") from exc
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                if not row.get("selector_scope_status"):
                    continue
                records.append(parse_record(path, cap_bits, row))
    return records


def side_counts(records: list[GridRecord]) -> Counter[str]:
    return Counter(record.side for record in records)


def bool_count(records: list[GridRecord], attr: str) -> str:
    known = [getattr(record, attr) for record in records if getattr(record, attr) is not None]
    return f"{sum(1 for value in known if value)}/{len(known)}" if known else "-"


def write_summary(records: list[GridRecord], output: Path) -> None:  # noqa: C901
    output.parent.mkdir(parents=True, exist_ok=True)
    scoped = [record for record in records if record.selector_scope_status == "theorem_scope_candidate"]
    rows = sorted({record.row for record in scoped})
    cap_bits = sorted({record.cap_bits for record in scoped})

    lines: list[str] = [
        "# L5 Selector Transition Grid Summary",
        "",
        "Generated from `tools/analyze_l5_selector_transition_grid.py`.",
        "",
        "## Overall",
        "",
        f"- input records with selector status: {len(records)}",
        f"- theorem-scope candidates: {len(scoped)}",
        f"- rows: {', '.join(f'({n},{u})' for n, u in rows) or '-'}",
        f"- cap-bit values present: {', '.join(str(value) for value in cap_bits) or '-'}",
        f"- selector hits: {sum(1 for record in scoped if record.selector_hit)}",
        f"- exact selector certificates: {bool_count(scoped, 'beta_corrected_pass')} corrected beta carry",
        f"- prefix residue identity: {bool_count(scoped, 'prefix_q_residue_matches_gap_beta')}",
        "",
        "## By Cap Bits",
        "",
        "| cap_bits | records | left | inside | right | hits | min outside gap/W | "
        "min right gap/W | corrected carry | prefix identity | no wrap | endpoint floors |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for bit in cap_bits:
        group = [record for record in scoped if record.cap_bits == bit]
        counts = side_counts(group)
        outside = [record.gap_over_width for record in group if record.side != "inside"]
        right = [record.gap_over_width for record in group if record.side == "right"]
        lines.append(
            "| "
            f"{bit} | {len(group)} | {counts['left']} | {counts['inside']} | {counts['right']} | "
            f"{sum(1 for record in group if record.selector_hit)} | "
            f"{min(outside):.6g}" if outside else "| "
        )
        if outside:
            lines[-1] += (
                f" | {min(right):.6g}" if right else " | -"
            ) + (
                f" | {bool_count(group, 'beta_corrected_pass')} | "
                f"{bool_count(group, 'prefix_q_residue_matches_gap_beta')} | "
                f"{bool_count(group, 'no_wrap_pass')} | "
                f"{bool_count(group, 'endpoint_floor_safe_all')} |"
            )

    lines.extend(
        [
            "",
            "## By Row",
            "",
            "| row | first right B | first all-right B | closest inside count | min outside gap/W | "
            "min right gap/W | max width bits | selector hits |",
            "|---|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for row in rows:
        row_records = [record for record in scoped if record.row == row]
        row_bits = sorted({record.cap_bits for record in row_records})
        first_right = "-"
        first_all_right = "-"
        for bit in row_bits:
            bit_group = [record for record in row_records if record.cap_bits == bit]
            if first_right == "-" and any(record.side == "right" for record in bit_group):
                first_right = str(bit)
            if first_all_right == "-" and bit_group and all(record.side == "right" for record in bit_group):
                first_all_right = str(bit)
        outside = [record.gap_over_width for record in row_records if record.side != "inside"]
        right = [record.gap_over_width for record in row_records if record.side == "right"]
        width_bits = [log2(record.w_p) for record in row_records if record.w_p > 0]
        inside_count = sum(1 for record in row_records if record.side == "inside")
        if outside:
            line = (
                f"| ({row[0]},{row[1]}) | {first_right} | {first_all_right} | "
                f"{inside_count} | {min(outside):.6g} | "
            )
        else:
            line = f"| ({row[0]},{row[1]}) | {first_right} | {first_all_right} | {inside_count} | - | "
        lines.append(line)
        if outside:
            lines[-1] += f"{min(right):.6g}" if right else "-"
            lines[-1] += (
                f" | {max(width_bits):.3f} | "
                f"{sum(1 for record in row_records if record.selector_hit)} |"
            )

    lines.extend(
        [
            "",
            "## Closest Outside Records",
            "",
            "| cap_bits | row | source | p | side | gap/W | signed gap bits | width bits | "
            "H count | carry nu | carry delta mod | beta mismatch |",
            "|---:|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    outside_records = sorted(
        (record for record in scoped if record.side != "inside"),
        key=lambda record: (record.gap_over_width, record.cap_bits, record.row, record.p_index),
    )
    for record in outside_records[:40]:
        signed_bits = log2(abs(record.signed_gap)) if record.signed_gap else 0.0
        width_bits = log2(record.w_p) if record.w_p else 0.0
        lines.append(
            f"| {record.cap_bits} | ({record.length},{record.odd_steps}) | `{record.source}` | "
            f"{record.p_index} | {record.side} | {record.gap_over_width:.6g} | "
            f"{signed_bits:.3f} | {width_bits:.3f} | "
            f"{'' if record.h_q_count is None else record.h_q_count} | "
            f"{'' if record.beta_carry_nu is None else f'2^{log2(record.beta_carry_nu):.2f}'} | "
            f"{'' if record.beta_carry_delta_mod is None else f'2^{log2(record.beta_carry_delta_mod):.2f}'} | "
            f"{'' if record.beta_high_block_mismatch is None else f'2^{log2(record.beta_high_block_mismatch):.2f}'} |"
        )

    lines.extend(
        [
            "",
            "## Carry Parameterization",
            "",
            "| row | cap_bits | carry nu counts | corrected carry | prefix identity | slack bits | "
            "endpoint remainder bits |",
            "|---|---:|---|---:|---:|---|---|",
        ]
    )
    for row in rows:
        for bit in cap_bits:
            group = [record for record in scoped if record.row == row and record.cap_bits == bit]
            if not group:
                continue
            nu_summary = compact_counter([record.beta_carry_nu for record in group])
            slack = [
                record.cap_phase_room_slack_bits
                for record in group
                if record.cap_phase_room_slack_bits is not None
            ]
            remainders = [
                record.cap_endpoint_remainder
                for record in group
                if record.cap_endpoint_remainder is not None
            ]
            lines.append(
                f"| ({row[0]},{row[1]}) | {bit} | `{nu_summary}` | "
                f"{bool_count(group, 'beta_corrected_pass')} | "
                f"{bool_count(group, 'prefix_q_residue_matches_gap_beta')} | "
                f"{quantiles(slack)} | {bit_profile(remainders)} |"
            )

    by_source: dict[tuple[int, int, str], list[GridRecord]] = defaultdict(list)
    for record in scoped:
        by_source[(*record.row, record.source)].append(record)

    lines.extend(
        [
            "",
            "## Source Stability",
            "",
            "| row | source | B range | sides | min gap/W | p indices |",
            "|---|---|---|---|---:|---|",
        ]
    )
    for (length, odd_steps, source), group in sorted(by_source.items()):
        bits = sorted({record.cap_bits for record in group})
        sides = Counter(record.side for record in group)
        p_indices = sorted({record.p_index for record in group})
        lines.append(
            f"| ({length},{odd_steps}) | `{source}` | {bits[0]}-{bits[-1]} | "
            f"`{dict(sides)}` | {min(record.gap_over_width for record in group):.6g} | "
            f"`{p_indices[:12]}{'...' if len(p_indices) > 12 else ''}` |"
        )

    output.write_text("\n".join(lines) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--pattern",
        default="working_data/l5_selector_transition_grid_2row_B*_20260624.csv",
        help="glob for full records CSV files",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/l5_selector_transition_grid_2row_summary_20260624.md"),
    )
    args = parser.parse_args()
    records = read_records(args.pattern)
    write_summary(records, args.output)
    print(args.output)


if __name__ == "__main__":
    main()
