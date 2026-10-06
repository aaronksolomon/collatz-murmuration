"""Analyze terminal-carry proxies from existing L5 transition-grid CSVs."""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path


def parse_optional_int(value: str | None) -> int | None:
    if value is None or value == "":
        return None
    return int(value)


def parse_optional_bool(value: str | None) -> bool | None:
    if value is None or value == "":
        return None
    return value == "1"


@dataclass(frozen=True)
class CarryRecord:
    cap_bits: int
    length: int
    odd_steps: int
    source: str
    p_index: int
    q_b: int
    alpha_p: int
    beta_p: int
    width: int
    q_modulus: int
    t_modulus: int
    cap_phase_numerator: int
    tc_delta: int | None
    tc_tau: int | None
    tc_g_plus: int | None
    tc_exact_field: bool | None
    tc_loose_field: bool | None
    tc_class: str | None

    @property
    def side(self) -> str:
        if self.q_b < self.alpha_p:
            return "left"
        if self.q_b > self.beta_p:
            return "right"
        return "inside"

    @property
    def gap(self) -> int:
        return self.q_b - self.beta_p

    @property
    def gap_over_width(self) -> float:
        return self.gap / self.width

    @property
    def denominator(self) -> int:
        return 2**self.length - 3**self.odd_steps

    @property
    def q_shadow_gap(self) -> Fraction:
        return Fraction(self.cap_phase_numerator, self.denominator * self.q_modulus)

    @property
    def tc_threshold(self) -> Fraction:
        return Fraction((self.width - 1) * self.t_modulus, self.q_modulus)

    @property
    def loose_threshold(self) -> Fraction:
        return Fraction(self.width * self.t_modulus, self.q_modulus)

    @property
    def tc_exact(self) -> bool:
        if self.tc_exact_field is not None:
            return self.tc_exact_field
        return self.side == "right" and Fraction(0, 1) < self.q_shadow_gap <= self.tc_threshold

    @property
    def tc_loose(self) -> bool:
        if self.tc_loose_field is not None:
            return self.tc_loose_field
        return self.side == "right" and Fraction(0, 1) < self.q_shadow_gap < self.loose_threshold

    @property
    def normalized_q_shadow_gap(self) -> Fraction:
        if self.loose_threshold <= 0:
            return Fraction(0, 1)
        return self.q_shadow_gap / self.loose_threshold

    @property
    def g_plus_proxy(self) -> Fraction:
        return Fraction(self.gap, self.width)


def read_records(pattern: str) -> list[CarryRecord]:
    records: list[CarryRecord] = []
    for path in sorted(Path().glob(pattern)):
        cap_bits = int(path.name.split("_B", 1)[1].split("_", 1)[0])
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                if row.get("selector_scope_status") != "theorem_scope_candidate":
                    continue
                q_modulus = int(row["cap_harmful_q_modulus"])
                t_modulus = int(row["cap_harmful_t_modulus"])
                records.append(
                    CarryRecord(
                        cap_bits=cap_bits,
                        length=int(row["length"]),
                        odd_steps=int(row["odd_steps"]),
                        source=row["source"],
                        p_index=int(row["active_interval_index"]),
                        q_b=int(row["prefix_base_q"]),
                        alpha_p=int(row["active_interval_first"]),
                        beta_p=int(row["active_interval_last"]),
                        width=int(row["active_interval_width"]),
                        q_modulus=q_modulus,
                        t_modulus=t_modulus,
                        cap_phase_numerator=int(row["cap_phase_numerator"]),
                        tc_delta=parse_optional_int(row.get("tc_delta")),
                        tc_tau=parse_optional_int(row.get("tc_tau")),
                        tc_g_plus=parse_optional_int(row.get("tc_g_plus")),
                        tc_exact_field=parse_optional_bool(row.get("tc_exact")),
                        tc_loose_field=parse_optional_bool(row.get("tc_loose")),
                        tc_class=row.get("tc_class") or None,
                    )
                )
    return records


def fraction_float(value: Fraction) -> float:
    return value.numerator / value.denominator


def write_summary(records: list[CarryRecord], output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    scoped = records
    rights = [record for record in scoped if record.side == "right"]
    near_loose = sorted(rights, key=lambda record: fraction_float(record.normalized_q_shadow_gap))
    rows = sorted({(record.length, record.odd_steps) for record in scoped})
    lines: list[str] = [
        "# L5 Terminal-Carry Scan",
        "",
        "Derived from the existing transition-grid CSV exports.",
        "",
        "## Overall",
        "",
        f"- theorem-scope records: {len(scoped)}",
        f"- right-side records: {len(rights)}",
        f"- exact TC witnesses: {sum(1 for record in rights if record.tc_exact)}",
        f"- loose hard-band TC witnesses: {sum(1 for record in rights if record.tc_loose)}",
        f"- skipped right records: {sum(1 for record in rights if record.tc_class == 'skipped_right')}",
        f"- adjacent safe records: {sum(1 for record in rights if record.tc_class == 'adjacent_safe')}",
        f"- adjacent boundary records: {sum(1 for record in rights if record.tc_class == 'adjacent_boundary')}",
        (
            f"- minimum sampled right gap/width: {min(record.gap_over_width for record in rights):.9g}"
            if rights
            else "- minimum sampled right gap/width: -"
        ),
        (
            f"- minimum sampled q-shadow ratio to loose threshold: "
            f"{fraction_float(min((record.normalized_q_shadow_gap for record in rights), default=Fraction(0, 1))):.9g}"
            if rights
            else "- minimum sampled q-shadow ratio to loose threshold: -"
        ),
        "",
        "## By Row",
        "",
        "| row | first right B | right records | exact TC | loose TC | min gap/W | min q-gap /(LW/M) |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        group = [record for record in rights if (record.length, record.odd_steps) == row]
        first_right = min((record.cap_bits for record in group), default="-")
        min_gap = min((record.gap_over_width for record in group), default=None)
        min_q = min((fraction_float(record.normalized_q_shadow_gap) for record in group), default=None)
        lines.append(
            f"| ({row[0]},{row[1]}) | {first_right} | {len(group)} | "
            f"{sum(1 for record in group if record.tc_exact)} | "
            f"{sum(1 for record in group if record.tc_loose)} | "
            f"{'-' if min_gap is None else f'{min_gap:.9g}'} | "
            f"{'-' if min_q is None else f'{min_q:.9g}'} |"
        )

    lines.extend(
        [
            "",
            "## Direct Class Counts",
            "",
            "| row | skipped_right | adjacent_safe | adjacent_boundary | terminal_carry | other_right |",
            "|---|---:|---:|---:|---:|---:|",
        ]
    )
    for row in rows:
        group = [record for record in rights if (record.length, record.odd_steps) == row]
        known_classes = {
            "skipped_right",
            "adjacent_safe",
            "adjacent_boundary",
            "terminal_carry",
            None,
        }
        other_right = sum(1 for record in group if record.tc_class not in known_classes)
        lines.append(
            f"| ({row[0]},{row[1]}) | "
            f"{sum(1 for record in group if record.tc_class == 'skipped_right')} | "
            f"{sum(1 for record in group if record.tc_class == 'adjacent_safe')} | "
            f"{sum(1 for record in group if record.tc_class == 'adjacent_boundary')} | "
            f"{sum(1 for record in group if record.tc_class == 'terminal_carry')} | "
            f"{other_right} |"
        )

    lines.extend(
        [
            "",
            "## Closest To Terminal Carry",
            "",
            "| B | row | source | p | class | Delta | g+ | tau | gap/W | "
            "q-gap /(LW/M) | q-gap /(((W-1)L)/M) | exact TC | loose TC |",
            "|---:|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for record in near_loose[:40]:
        exact_ratio = (
            fraction_float(record.q_shadow_gap / record.tc_threshold)
            if record.tc_threshold > 0
            else 0.0
        )
        lines.append(
            f"| {record.cap_bits} | ({record.length},{record.odd_steps}) | `{record.source}` | "
            f"{record.p_index} | {record.tc_class or '-'} | "
            f"{'' if record.tc_delta is None else record.tc_delta} | "
            f"{'' if record.tc_g_plus is None else record.tc_g_plus} | "
            f"{'' if record.tc_tau is None else record.tc_tau} | "
            f"{record.gap_over_width:.9g} | "
            f"{fraction_float(record.normalized_q_shadow_gap):.9g} | "
            f"{exact_ratio:.9g} | {int(record.tc_exact)} | {int(record.tc_loose)} |"
        )

    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "- `exact TC` uses the endpoint-precise threshold "
            "`0 < q_p(Q)-m_A <= (W-1)L/M`.",
            "- `loose TC` uses the broader hard-band threshold "
            "`0 < q_p(Q)-m_A < LW/M`.",
            "- If both counts stay zero and the closest normalized ratio stays "
            "well above `1`, the current panel is still far from terminal carry.",
        ]
    )
    output.write_text("\n".join(lines) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--pattern",
        default="working_data/l5_selector_transition_grid_2row_B*_20260624.csv",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/l5_terminal_carry_scan_20260624.md"),
    )
    args = parser.parse_args()
    records = read_records(args.pattern)
    write_summary(records, args.output)
    print(args.output)


if __name__ == "__main__":
    main()
