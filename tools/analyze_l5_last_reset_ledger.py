"""Build the L5 last-reset signed-kernel ledger for active cap records."""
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
class LastResetRow:
    """One active record with last-reset diagnostics."""

    source_csv: Path
    row_index: int
    length: int
    odd_steps: int
    source: str
    formal_hard: bool
    active_index: int
    suffix_start: int
    reset_index: int | None
    reset_distance: int | None
    ab_bit: int | None
    word_bit: int | None
    reset_type: str
    same_branch_log2: float | None
    s_t: Fraction
    s_after: Fraction | None
    s_reset: Fraction | None
    sigma_t: Fraction
    sigma_after: Fraction | None
    sigma_reset: Fraction | None
    ab_floor: Fraction
    floor_gap: Fraction
    centered_defect_reset: Fraction | None
    above_shield_reset: Fraction | None
    selector_scope: str
    return_class: str
    cap_phase_p_interval_pass: bool | None
    cap_phase_forbidden_residue: bool | None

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


def fraction_float(value: Fraction | None) -> float | None:
    """Convert an optional fraction to float."""
    if value is None:
        return None
    return float(value)


def log2_abs_fraction(value: Fraction | None) -> float | None:
    """Return log2 absolute value for an optional fraction."""
    if value is None or value == 0:
        return None
    return log2(abs(value.numerator)) - log2(value.denominator)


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


def score_row(path: Path, row_index: int, row: dict[str, str]) -> LastResetRow | None:
    """Score one CSV row, returning None when there is no active interval."""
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
    ab_rhos = rho_vector(ab_word)
    ab_values = tuple(Fraction(rho, denominator) for rho in ab_rhos)
    ab_floor = min(ab_values)
    q_values = transported_values_at_entrance(word, entrance=suffix_start, x=q_base)
    q_floor = min(q_values)
    floor_gap = ab_floor - q_floor
    s_values = tuple(Fraction(rho, 1) - denominator * q for rho, q in zip(ab_rhos, q_values, strict=True))
    sigma_values = tuple(ab - q for ab, q in zip(ab_values, q_values, strict=True))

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
    sigma_reset = None if reset_index is None else sigma_values[reset_index]
    centered_defect_reset = None if reset_index is None else sigma_reset - floor_gap
    above_shield_reset = None if reset_index is None else -sigma_reset
    return LastResetRow(
        source_csv=path,
        row_index=row_index,
        length=length,
        odd_steps=odd_steps,
        source=text(row.get("source")),
        formal_hard=parse_bool(row.get("formal_hard_band_pass")) is True,
        active_index=active_index,
        suffix_start=suffix_start,
        reset_index=reset_index,
        reset_distance=reset_distance,
        ab_bit=ab_bit,
        word_bit=word_bit,
        reset_type=reset_type,
        same_branch_log2=same_branch_log2,
        s_t=s_values[active_index],
        s_after=None if after_index is None else s_values[after_index],
        s_reset=None if reset_index is None else s_values[reset_index],
        sigma_t=sigma_values[active_index],
        sigma_after=None if after_index is None else sigma_values[after_index],
        sigma_reset=sigma_reset,
        ab_floor=ab_floor,
        floor_gap=floor_gap,
        centered_defect_reset=centered_defect_reset,
        above_shield_reset=above_shield_reset,
        selector_scope=text(row.get("selector_scope_status")),
        return_class=text(row.get("return_class")),
        cap_phase_p_interval_pass=parse_bool(row.get("cap_phase_p_interval_pass")),
        cap_phase_forbidden_residue=parse_bool(row.get("cap_phase_forbidden_residue")),
    )


def read_rows(paths: tuple[Path, ...]) -> list[LastResetRow]:
    """Read and score all active rows."""
    records: list[LastResetRow] = []
    for path in paths:
        with path.open(newline="") as handle:
            for row_index, row in enumerate(csv.DictReader(handle)):
                record = score_row(path, row_index, row)
                if record is not None:
                    records.append(record)
    return records


def frac_cell(value: Fraction | None) -> str:
    """Return CSV-friendly exact fraction text."""
    if value is None:
        return ""
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def write_csv(path: Path, records: list[LastResetRow]) -> None:
    """Write derived ledger rows."""
    fields = [
        "source_csv",
        "row_index",
        "length",
        "odd_steps",
        "source",
        "formal_hard",
        "active_index",
        "suffix_start",
        "reset_index",
        "reset_distance",
        "reset_type",
        "same_branch_log2",
        "S_t",
        "S_after",
        "S_reset",
        "sigma_t",
        "sigma_after",
        "sigma_reset",
        "floor_gap",
        "centered_defect_reset",
        "above_shield_reset",
        "centered_defect_reset_over_mA",
        "above_shield_reset_over_mA",
        "selector_scope",
        "return_class",
        "cap_phase_p_interval_pass",
        "cap_phase_forbidden_residue",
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
                    "suffix_start": record.suffix_start,
                    "reset_index": "" if record.reset_index is None else record.reset_index,
                    "reset_distance": "" if record.reset_distance is None else record.reset_distance,
                    "reset_type": record.reset_type,
                    "same_branch_log2": ""
                    if record.same_branch_log2 is None
                    else f"{record.same_branch_log2:.17g}",
                    "S_t": frac_cell(record.s_t),
                    "S_after": frac_cell(record.s_after),
                    "S_reset": frac_cell(record.s_reset),
                    "sigma_t": frac_cell(record.sigma_t),
                    "sigma_after": frac_cell(record.sigma_after),
                    "sigma_reset": frac_cell(record.sigma_reset),
                    "floor_gap": frac_cell(record.floor_gap),
                    "centered_defect_reset": frac_cell(record.centered_defect_reset),
                    "above_shield_reset": frac_cell(record.above_shield_reset),
                    "centered_defect_reset_over_mA": frac_cell(
                        None
                        if record.centered_defect_reset is None
                        else record.centered_defect_reset / record.ab_floor
                    ),
                    "above_shield_reset_over_mA": frac_cell(
                        None
                        if record.above_shield_reset is None
                        else record.above_shield_reset / record.ab_floor
                    ),
                    "selector_scope": record.selector_scope,
                    "return_class": record.return_class,
                    "cap_phase_p_interval_pass": ""
                    if record.cap_phase_p_interval_pass is None
                    else int(record.cap_phase_p_interval_pass),
                    "cap_phase_forbidden_residue": ""
                    if record.cap_phase_forbidden_residue is None
                    else int(record.cap_phase_forbidden_residue),
                }
            )


def markdown_summary(records: list[LastResetRow], *, show: int) -> str:
    """Return a Markdown summary."""
    lines = [
        "# L5 Last-Reset Ledger",
        "",
        "Reset type uses AB/survivor bits: `a0_w1` is a negative reset and `a1_w0` is a positive reset.",
        "",
        "## Summary",
        "",
        (
            "| group | records | formal hard | reset types | selector scopes | "
            "return classes | log2 same-branch | log2 |S_t| | "
            "log2 centered defect reset | log2 above shield reset |"
        ),
        "|---|---:|---:|---|---|---|---|---|---|---|",
    ]
    groups = {
        "active": records,
        "formal_hard": [record for record in records if record.formal_hard],
        "negative_reset": [record for record in records if record.reset_type == "a0_w1"],
        "positive_reset": [record for record in records if record.reset_type == "a1_w0"],
        "theorem_scope": [record for record in records if record.selector_scope == "theorem_scope_candidate"],
    }
    for name, group in groups.items():
        lines.append(
            "| "
            + " | ".join(
                [
                    name,
                    str(len(group)),
                    str(sum(record.formal_hard for record in group)),
                    compact(Counter(record.reset_type for record in group)),
                    compact(Counter(record.selector_scope for record in group)),
                    compact(Counter(record.return_class for record in group)),
                    profile([record.same_branch_log2 for record in group]),
                    profile([log2_abs_fraction(record.s_t) for record in group]),
                    profile([log2_abs_fraction(record.centered_defect_reset) for record in group]),
                    profile([log2_abs_fraction(record.above_shield_reset) for record in group]),
                ]
            )
            + " |"
        )

    ordered = sorted(
        records,
        key=lambda record: (
            record.formal_hard is False,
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
                "| row | source | hard | active | reset | dist | log2 same | "
                "log2 |S_t| | log2 centered reset | log2 above shield | "
                "selector | return | p-interval |"
            ),
            "|---|---|---:|---:|---|---:|---:|---:|---:|---:|---|---|---:|",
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
                    f"{log2_abs_fraction(record.s_t):.6g}",
                    ""
                    if log2_abs_fraction(record.centered_defect_reset) is None
                    else f"{log2_abs_fraction(record.centered_defect_reset):.6g}",
                    ""
                    if log2_abs_fraction(record.above_shield_reset) is None
                    else f"{log2_abs_fraction(record.above_shield_reset):.6g}",
                    f"`{record.selector_scope}`",
                    f"`{record.return_class}`",
                    ""
                    if record.cap_phase_p_interval_pass is None
                    else str(int(record.cap_phase_p_interval_pass)),
                ]
            )
            + " |"
        )
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "- Negative resets (`a0_w1`) are the algebraic branch expected to force direct centered damage.",
            "- Positive resets (`a1_w0`) are the above-side shield branch that needs D3/L5B or selector conversion.",
            (
                "- `log2 same-branch` measures how much same-branch propagation "
                "separates the reset from the active contact."
            ),
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Run the last-reset analyzer."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--show", type=int, default=20)
    parser.add_argument("--output-csv", type=Path)
    args = parser.parse_args()

    records = read_rows(tuple(args.csv))
    if args.output_csv is not None:
        write_csv(args.output_csv, records)
    print(markdown_summary(records, show=args.show))


if __name__ == "__main__":
    main()
