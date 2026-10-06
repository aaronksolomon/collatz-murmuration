"""Audit positive-reset L5 bridge prerequisites on active cap records."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite, log2
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cycle_denominator, rho_vector, uniform_ab_parity_vector
from tools.probe_l5_centered_corridor import transported_values_at_entrance


@dataclass(frozen=True)
class BridgeRow:
    """One active positive-reset bridge audit row."""

    source_csv: Path
    row_index: int
    length: int
    odd_steps: int
    source: str
    formal_hard: bool
    active_index: int
    reset_index: int | None
    reset_distance: int | None
    reset_type: str
    same_branch_log2: float | None
    lambda_collapse: bool | None
    shield_positive: bool | None
    cap_member: bool
    sigma_t_over_m_a: Fraction
    h_a_t_over_m_a: Fraction
    cap_gap_over_m_a: Fraction
    shield_over_m_a: Fraction | None
    selector_scope: str
    return_class: str
    cap_phase_p_interval_pass: bool | None

    @property
    def row(self) -> str:
        """Return compact row label."""
        return f"({self.length},{self.odd_steps})"


def parse_bool(value: str | None) -> bool | None:
    """Parse optional 0/1 bool fields."""
    if value is None or value == "":
        return None
    return value == "1"


def text(value: str | None, default: str = "-") -> str:
    """Return nonempty text."""
    return value if value else default


def parse_word(row: dict[str, str]) -> tuple[int, ...]:
    """Parse the word string from a CSV row."""
    word_text = row.get("word", "").strip()
    if not word_text:
        raise ValueError("row is missing word")
    return tuple(int(char) for char in word_text)


def last_mismatch_before(
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
    *,
    index: int,
) -> tuple[int | None, int | None]:
    """Return the last mismatch index before ``index`` and its distance."""
    length = len(word)
    for distance in range(1, length + 1):
        candidate = (index - distance) % length
        if word[candidate] != ab_word[candidate]:
            return candidate, distance
    return None, None


def same_branch_log2_multiplier(word: tuple[int, ...], *, start: int, stop: int) -> float:
    """Return log2 product of survivor multipliers from start to stop."""
    length = len(word)
    distance = (stop - start) % length
    total = 0.0
    for step in range(distance):
        bit = word[(start + step) % length]
        total += log2(3 / 2) if bit else -1.0
    return total


def frac_cell(value: Fraction | None) -> str:
    """Return CSV-friendly exact fraction text."""
    if value is None:
        return ""
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def frac_float(value: Fraction | None) -> float | None:
    """Convert an optional fraction to float."""
    if value is None:
        return None
    return float(value)


def profile(values: list[float | None]) -> str:
    """Return min/q50/q90/max for finite optional floats."""
    finite = sorted(value for value in values if value is not None and isfinite(value))
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]:.6g}/{median(finite):.6g}/{q90:.6g}/{finite[-1]:.6g}"


def compact(counter: Counter[str], *, top: int = 8) -> str:
    """Return compact counter text."""
    if not counter:
        return "-"
    return ", ".join(f"`{key}`={value}" for key, value in counter.most_common(top))


def score_row(path: Path, row_index: int, row: dict[str, str], *, kappa: float) -> BridgeRow | None:
    """Score one active row."""
    if not row.get("active_interval_index"):
        return None
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    word = parse_word(row)
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    denominator = cycle_denominator(ab_word)
    if denominator <= 0:
        raise ValueError(f"nonpositive denominator for row {(length, odd_steps)}")

    active_index = int(row["active_interval_index"])
    suffix_start = int(row["suffix_start"])
    q_base = int(row["prefix_base_q"])
    ab_values = tuple(Fraction(rho, denominator) for rho in rho_vector(ab_word))
    ab_floor = min(ab_values)
    q_values = transported_values_at_entrance(word, entrance=suffix_start, x=q_base)
    q_t = q_values[active_index]
    sigma_t = ab_values[active_index] - q_t
    h_a_t = ab_values[active_index] - ab_floor
    cap_gap = sigma_t - h_a_t

    reset_index, reset_distance = last_mismatch_before(word, ab_word, index=active_index)
    after_index = None if reset_index is None else (reset_index + 1) % length
    ab_bit = None if reset_index is None else ab_word[reset_index]
    word_bit = None if reset_index is None else word[reset_index]
    reset_type = "none" if reset_index is None else f"a{ab_bit}_w{word_bit}"
    same_branch_log2 = (
        None
        if reset_index is None or after_index is None
        else same_branch_log2_multiplier(word, start=after_index, stop=active_index)
    )
    lambda_collapse = None
    if same_branch_log2 is not None:
        lambda_collapse = same_branch_log2 <= log2(4 * kappa / length)
    sigma_reset = None if reset_index is None else ab_values[reset_index] - q_values[reset_index]
    shield = None if sigma_reset is None else -sigma_reset

    return BridgeRow(
        source_csv=path,
        row_index=row_index,
        length=length,
        odd_steps=odd_steps,
        source=text(row.get("source")),
        formal_hard=parse_bool(row.get("formal_hard_band_pass")) is True,
        active_index=active_index,
        reset_index=reset_index,
        reset_distance=reset_distance,
        reset_type=reset_type,
        same_branch_log2=same_branch_log2,
        lambda_collapse=lambda_collapse,
        shield_positive=None if shield is None else shield > 0,
        cap_member=cap_gap >= 0,
        sigma_t_over_m_a=sigma_t / ab_floor,
        h_a_t_over_m_a=h_a_t / ab_floor,
        cap_gap_over_m_a=cap_gap / ab_floor,
        shield_over_m_a=None if shield is None else shield / ab_floor,
        selector_scope=text(row.get("selector_scope_status")),
        return_class=text(row.get("return_class")),
        cap_phase_p_interval_pass=parse_bool(row.get("cap_phase_p_interval_pass")),
    )


def read_rows(paths: tuple[Path, ...], *, kappa: float) -> list[BridgeRow]:
    """Read and score rows from cap-residue CSVs."""
    records: list[BridgeRow] = []
    for path in paths:
        with path.open(newline="") as handle:
            for row_index, row in enumerate(csv.DictReader(handle)):
                record = score_row(path, row_index, row, kappa=kappa)
                if record is not None:
                    records.append(record)
    return records


def write_csv(path: Path, records: list[BridgeRow]) -> None:
    """Write exact derived bridge rows."""
    fields = [
        "source_csv",
        "row_index",
        "length",
        "odd_steps",
        "source",
        "formal_hard",
        "active_index",
        "reset_index",
        "reset_distance",
        "reset_type",
        "same_branch_log2",
        "lambda_collapse",
        "shield_positive",
        "cap_member",
        "sigma_t_over_mA",
        "h_A_t_over_mA",
        "cap_gap_over_mA",
        "shield_over_mA",
        "selector_scope",
        "return_class",
        "cap_phase_p_interval_pass",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for record in records:
            writer.writerow(
                {
                    "source_csv": record.source_csv.as_posix(),
                    "row_index": record.row_index,
                    "length": record.length,
                    "odd_steps": record.odd_steps,
                    "source": record.source,
                    "formal_hard": int(record.formal_hard),
                    "active_index": record.active_index,
                    "reset_index": "" if record.reset_index is None else record.reset_index,
                    "reset_distance": "" if record.reset_distance is None else record.reset_distance,
                    "reset_type": record.reset_type,
                    "same_branch_log2": ""
                    if record.same_branch_log2 is None
                    else f"{record.same_branch_log2:.17g}",
                    "lambda_collapse": ""
                    if record.lambda_collapse is None
                    else int(record.lambda_collapse),
                    "shield_positive": ""
                    if record.shield_positive is None
                    else int(record.shield_positive),
                    "cap_member": int(record.cap_member),
                    "sigma_t_over_mA": frac_cell(record.sigma_t_over_m_a),
                    "h_A_t_over_mA": frac_cell(record.h_a_t_over_m_a),
                    "cap_gap_over_mA": frac_cell(record.cap_gap_over_m_a),
                    "shield_over_mA": frac_cell(record.shield_over_m_a),
                    "selector_scope": record.selector_scope,
                    "return_class": record.return_class,
                    "cap_phase_p_interval_pass": ""
                    if record.cap_phase_p_interval_pass is None
                    else int(record.cap_phase_p_interval_pass),
                }
            )


def markdown_summary(records: list[BridgeRow], *, kappa: float, show: int) -> str:
    """Return a Markdown summary."""
    threshold_text = f"log2(4*kappa/n), kappa={kappa:g}"
    groups = {
        "active": records,
        "formal_hard": [record for record in records if record.formal_hard],
        "positive_reset": [record for record in records if record.reset_type == "a1_w0"],
        "formal_hard_positive": [
            record for record in records if record.formal_hard and record.reset_type == "a1_w0"
        ],
        "theorem_scope": [record for record in records if record.selector_scope == "theorem_scope_candidate"],
    }
    lines = [
        "# L5 Positive-Reset Bridge Audit",
        "",
        f"Multiplier-collapse threshold: `{threshold_text}`.",
        "",
        "Cap membership is `sigma_t >= h_A(t)`, equivalently `q_t <= m_A`.",
        "",
        "## Summary",
        "",
        (
            "| group | records | formal hard | reset types | lambda collapsed | "
            "shield positive | cap member | log2 Lambda | cap gap/mA | shield/mA | "
            "selector scopes | return classes |"
        ),
        "|---|---:|---:|---|---:|---:|---:|---|---|---|---|---|",
    ]
    for name, group in groups.items():
        lines.append(
            "| "
            + " | ".join(
                [
                    name,
                    str(len(group)),
                    str(sum(record.formal_hard for record in group)),
                    compact(Counter(record.reset_type for record in group)),
                    str(sum(record.lambda_collapse is True for record in group)),
                    str(sum(record.shield_positive is True for record in group)),
                    str(sum(record.cap_member for record in group)),
                    profile([record.same_branch_log2 for record in group]),
                    profile([frac_float(record.cap_gap_over_m_a) for record in group]),
                    profile([frac_float(record.shield_over_m_a) for record in group]),
                    compact(Counter(record.selector_scope for record in group)),
                    compact(Counter(record.return_class for record in group)),
                ]
            )
            + " |"
        )

    ordered = sorted(
        records,
        key=lambda record: (
            record.formal_hard is False,
            record.reset_type != "a1_w0",
            record.reset_distance if record.reset_distance is not None else 10**9,
            record.source,
        ),
    )[:show]
    lines.extend(
        [
            "",
            "## Selected Records",
            "",
            (
                "| row | source | hard | active | reset | dist | log2 Lambda | "
                "collapsed | shield+ | cap member | cap gap/mA | shield/mA | selector | return |"
            ),
            "|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|",
        ]
    )
    for record in ordered:
        lines.append(
            "| "
            + " | ".join(
                [
                    record.row,
                    f"`{record.source}`",
                    str(int(record.formal_hard)),
                    str(record.active_index),
                    f"`{record.reset_type}`",
                    "" if record.reset_distance is None else str(record.reset_distance),
                    "" if record.same_branch_log2 is None else f"{record.same_branch_log2:.6g}",
                    "" if record.lambda_collapse is None else str(int(record.lambda_collapse)),
                    "" if record.shield_positive is None else str(int(record.shield_positive)),
                    str(int(record.cap_member)),
                    f"{float(record.cap_gap_over_m_a):.6g}",
                    "" if record.shield_over_m_a is None else f"{float(record.shield_over_m_a):.6g}",
                    f"`{record.selector_scope}`",
                    f"`{record.return_class}`",
                ]
            )
            + " |"
        )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Run the positive-reset bridge audit."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--kappa", type=float, default=10.0)
    parser.add_argument("--show", type=int, default=20)
    parser.add_argument("--output-csv", type=Path)
    args = parser.parse_args()

    records = read_rows(tuple(args.csv), kappa=args.kappa)
    if args.output_csv is not None:
        write_csv(args.output_csv, records)
    print(markdown_summary(records, kappa=args.kappa, show=args.show))


if __name__ == "__main__":
    main()
