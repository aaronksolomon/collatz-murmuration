"""Audit near-floor shadow sign and signed-Green repayment for L5 records."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import math
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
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
class HiddenPressureRow:
    """One near-floor phase audit row."""

    source_csv: Path
    row_index: int
    length: int
    odd_steps: int
    source: str
    formal_hard: bool
    active_index: int | None
    suffix_start: int
    phase: int
    phase_role: str
    near_floor_count: int
    h_over_m: Fraction
    theta_over_m: Fraction
    kappa_t: Fraction
    sigma_over_m: Fraction
    cap_member: bool
    target_window: bool
    reset_index: int | None
    reset_distance: int | None
    reset_type: str
    reset_lambda_log2: float | None
    reset_nlambda_over_k_log2: float | None
    parent_ridge_over_m: Fraction | None
    green_pos_log2: float | None
    green_neg_log2: float | None
    green_net_sign: int
    green_cancel_ratio: float | None
    green_dom_pos_phase: int | None
    green_dom_pos_log2: float | None
    green_dom_neg_phase: int | None
    green_dom_neg_log2: float | None
    dom_phase_separation: int | None
    selector_scope: str
    return_class: str

    @property
    def row(self) -> str:
        """Return compact row label."""
        return f"({self.length},{self.odd_steps})"


@dataclass(frozen=True)
class RowContext:
    """Cached AB-row data shared by all records in one row."""

    ab_word: tuple[int, ...]
    denominator: int
    ab_values: tuple[Fraction, ...]
    ab_floor: Fraction
    ab_over_m: tuple[float, ...]
    h_values: tuple[Fraction, ...]


def parse_bool(value: str | None) -> bool | None:
    """Parse optional 0/1 bool fields."""
    if value is None or value == "":
        return None
    return value == "1"


def parse_int(value: str | None) -> int | None:
    """Parse optional integer fields."""
    if value is None or value == "":
        return None
    return int(value)


def text(value: str | None, default: str = "-") -> str:
    """Return nonempty text."""
    return value if value else default


def parse_word(row: dict[str, str]) -> tuple[int, ...]:
    """Parse the word string from a CSV row."""
    word_text = row.get("word", "").strip()
    if not word_text:
        raise ValueError("row is missing word")
    return tuple(int(char) for char in word_text)


@cache
def row_context(length: int, odd_steps: int) -> RowContext:
    """Build cached AB-row context."""
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    denominator = cycle_denominator(ab_word)
    if denominator <= 0:
        raise ValueError(f"nonpositive denominator for row {(length, odd_steps)}")
    ab_values = tuple(Fraction(rho, denominator) for rho in rho_vector(ab_word))
    ab_floor = min(ab_values)
    return RowContext(
        ab_word=ab_word,
        denominator=denominator,
        ab_values=ab_values,
        ab_floor=ab_floor,
        ab_over_m=tuple(float(value / ab_floor) for value in ab_values),
        h_values=tuple(value - ab_floor for value in ab_values),
    )


def fraction_float(value: Fraction | None) -> float | None:
    """Convert an optional fraction to float."""
    if value is None:
        return None
    return float(value)


def log2_fraction(value: Fraction | None) -> float | None:
    """Return log2 for a positive optional fraction."""
    if value is None or value <= 0:
        return None
    return math.log2(value.numerator) - math.log2(value.denominator)


def profile(values: list[float | None]) -> str:
    """Return min/q50/q90/max for finite optional floats."""
    finite = sorted(value for value in values if value is not None and math.isfinite(value))
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]:.6g}/{median(finite):.6g}/{q90:.6g}/{finite[-1]:.6g}"


def compact(counter: Counter[str], *, top: int = 8) -> str:
    """Return compact counter text."""
    if not counter:
        return "-"
    return ", ".join(f"`{key}`={value}" for key, value in counter.most_common(top))


def frac_cell(value: Fraction | None) -> str:
    """Return CSV-friendly exact fraction text."""
    if value is None:
        return ""
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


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


def segment_lambda_log2(word: tuple[int, ...], *, start: int, stop: int) -> float:
    """Return log2 product of survivor same-branch multipliers from start to stop."""
    length = len(word)
    distance = (stop - start) % length
    total = 0.0
    for step in range(distance):
        bit = word[(start + step) % length]
        total += math.log2(3 / 2) if bit else -1.0
    return total


def cyclic_distance(length: int, left: int, right: int) -> int:
    """Return shortest cyclic distance between two phases."""
    forward = (right - left) % length
    return min(forward, length - forward)


GreenSummary = tuple[
    float | None,
    float | None,
    int,
    float | None,
    int | None,
    float | None,
    int | None,
    float | None,
    int | None,
]


def signed_green_summary(  # noqa: C901
    *,
    ab_word: tuple[int, ...],
    word: tuple[int, ...],
    ab_over_m: tuple[float, ...],
    target: int,
) -> GreenSummary:
    """Return log-scaled signed Green contribution diagnostics for ``target``."""
    length = len(word)
    lambda_logs = [0.0] * length
    running = 0.0
    for offset in range(1, length + 1):
        phase = (target - offset) % length
        lambda_logs[phase] = running
        bit = word[phase]
        running += math.log2(3 / 2) if bit else -1.0

    pos_logs: list[tuple[float, int]] = []
    neg_logs: list[tuple[float, int]] = []
    for phase, (ab_bit, word_bit) in enumerate(zip(ab_word, word, strict=True)):
        diff = ab_bit - word_bit
        if diff == 0:
            continue
        magnitude = 0.5 * (2.0 * ab_over_m[phase])
        if magnitude <= 0:
            continue
        contribution_log = math.log2(magnitude) + lambda_logs[phase]
        if diff > 0:
            pos_logs.append((contribution_log, phase))
        else:
            neg_logs.append((contribution_log, phase))

    def logsum(items: list[tuple[float, int]]) -> float | None:
        if not items:
            return None
        max_log = max(value for value, _phase in items)
        total = sum(2 ** (value - max_log) for value, _phase in items)
        return max_log + math.log2(total)

    pos_log = logsum(pos_logs)
    neg_log = logsum(neg_logs)
    dom_pos = max(pos_logs, default=(None, None))
    dom_neg = max(neg_logs, default=(None, None))
    dom_pos_log, dom_pos_phase = dom_pos
    dom_neg_log, dom_neg_phase = dom_neg
    separation = (
        None
        if dom_pos_phase is None or dom_neg_phase is None
        else cyclic_distance(length, dom_pos_phase, dom_neg_phase)
    )

    if pos_log is None and neg_log is None:
        return None, None, 0, None, None, None, None, None, None
    if pos_log is None:
        return None, neg_log, -1, 1.0, dom_pos_phase, dom_pos_log, dom_neg_phase, dom_neg_log, separation
    if neg_log is None:
        return pos_log, None, 1, 1.0, dom_pos_phase, dom_pos_log, dom_neg_phase, dom_neg_log, separation

    max_log = max(pos_log, neg_log)
    pos_scaled = 2 ** (pos_log - max_log)
    neg_scaled = 2 ** (neg_log - max_log)
    net = pos_scaled - neg_scaled
    cancel = abs(net) / (pos_scaled + neg_scaled)
    sign = 1 if net > 0 else -1 if net < 0 else 0
    return pos_log, neg_log, sign, cancel, dom_pos_phase, dom_pos_log, dom_neg_phase, dom_neg_log, separation


def score_row(
    path: Path,
    row_index: int,
    row: dict[str, str],
    *,
    kappa: float,
    near_factor: float,
    context: RowContext,
) -> list[HiddenPressureRow]:
    """Score one CSV row, returning near-floor and active rows."""
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    word = parse_word(row)
    suffix_start = int(row["suffix_start"])
    q_base = int(row["prefix_base_q"])
    q_values = transported_values_at_entrance(word, entrance=suffix_start, x=q_base)

    ab_word = context.ab_word
    ab_values = context.ab_values
    ab_floor = context.ab_floor
    h_values = context.h_values
    theta_values = tuple(ab_floor - q for q in q_values)
    sigma_values = tuple(ab - q for ab, q in zip(ab_values, q_values, strict=True))
    near_bound = Fraction(str(near_factor)) * ab_floor / length
    near_phases = [phase for phase, h_value in enumerate(h_values) if h_value <= near_bound]
    if not near_phases:
        near_phases = [min(range(length), key=lambda phase: (h_values[phase], phase))]
    best_phase = max(near_phases, key=lambda phase: (theta_values[phase], -h_values[phase], -phase))
    active_index = parse_int(row.get("active_interval_index"))
    phases = [(best_phase, "best_near_floor")]
    if active_index is not None and active_index != best_phase:
        phases.append((active_index, "active_index"))

    records = []
    for phase, phase_role in phases:
        theta = theta_values[phase]
        kappa_t = Fraction(length, 1) * theta / ab_floor
        cap_member = theta >= 0
        target_window = 0 < kappa_t <= Fraction(str(kappa))
        reset_index, reset_distance = last_mismatch_before(word, ab_word, index=phase)
        ab_bit = None if reset_index is None else ab_word[reset_index]
        word_bit = None if reset_index is None else word[reset_index]
        reset_type = "none" if reset_index is None else f"a{ab_bit}_w{word_bit}"
        reset_lambda_log2 = None
        reset_nlambda_over_k_log2 = None
        parent_ridge = None
        if reset_index is not None:
            reset_lambda_log2 = segment_lambda_log2(word, start=(reset_index + 1) % length, stop=phase)
            reset_nlambda_over_k_log2 = math.log2(length / kappa) + reset_lambda_log2
            parent_ridge = q_values[reset_index] - ab_values[reset_index]
        (
            green_pos_log2,
            green_neg_log2,
            green_net_sign,
            green_cancel_ratio,
            dom_pos_phase,
            dom_pos_log2,
            dom_neg_phase,
            dom_neg_log2,
            dom_separation,
        ) = signed_green_summary(
            ab_word=ab_word,
            word=word,
            ab_over_m=context.ab_over_m,
            target=phase,
        )
        records.append(
            HiddenPressureRow(
                source_csv=path,
                row_index=row_index,
                length=length,
                odd_steps=odd_steps,
                source=text(row.get("source")),
                formal_hard=parse_bool(row.get("formal_hard_band_pass")) is True,
                active_index=active_index,
                suffix_start=suffix_start,
                phase=phase,
                phase_role=phase_role,
                near_floor_count=len(near_phases),
                h_over_m=h_values[phase] / ab_floor,
                theta_over_m=theta / ab_floor,
                kappa_t=kappa_t,
                sigma_over_m=sigma_values[phase] / ab_floor,
                cap_member=cap_member,
                target_window=target_window,
                reset_index=reset_index,
                reset_distance=reset_distance,
                reset_type=reset_type,
                reset_lambda_log2=reset_lambda_log2,
                reset_nlambda_over_k_log2=reset_nlambda_over_k_log2,
                parent_ridge_over_m=None if parent_ridge is None else parent_ridge / ab_floor,
                green_pos_log2=green_pos_log2,
                green_neg_log2=green_neg_log2,
                green_net_sign=green_net_sign,
                green_cancel_ratio=green_cancel_ratio,
                green_dom_pos_phase=dom_pos_phase,
                green_dom_pos_log2=dom_pos_log2,
                green_dom_neg_phase=dom_neg_phase,
                green_dom_neg_log2=dom_neg_log2,
                dom_phase_separation=dom_separation,
                selector_scope=text(row.get("selector_scope_status")),
                return_class=text(row.get("return_class")),
            )
        )
    return records


def read_rows(paths: tuple[Path, ...], *, kappa: float, near_factor: float) -> list[HiddenPressureRow]:
    """Read and score CSV rows."""
    records: list[HiddenPressureRow] = []
    contexts: dict[tuple[int, int], RowContext] = {}
    for path in paths:
        with path.open(newline="") as handle:
            for row_index, row in enumerate(csv.DictReader(handle)):
                key = (int(row["length"]), int(row["odd_steps"]))
                context = contexts.get(key)
                if context is None:
                    context = row_context(*key)
                    contexts[key] = context
                records.extend(
                    score_row(
                        path,
                        row_index,
                        row,
                        kappa=kappa,
                        near_factor=near_factor,
                        context=context,
                    )
                )
    return records


def write_csv(path: Path, records: list[HiddenPressureRow]) -> None:
    """Write exact and log-scaled audit rows."""
    fields = [
        "source_csv",
        "row_index",
        "length",
        "odd_steps",
        "source",
        "formal_hard",
        "active_index",
        "phase",
        "phase_role",
        "near_floor_count",
        "h_over_mA",
        "theta_over_mA",
        "kappa_t",
        "sigma_over_mA",
        "cap_member",
        "target_window",
        "reset_index",
        "reset_distance",
        "reset_type",
        "reset_lambda_log2",
        "reset_nlambda_over_k_log2",
        "parent_ridge_over_mA",
        "green_pos_log2",
        "green_neg_log2",
        "green_net_sign",
        "green_cancel_ratio",
        "green_dom_pos_phase",
        "green_dom_pos_log2",
        "green_dom_neg_phase",
        "green_dom_neg_log2",
        "dom_phase_separation",
        "selector_scope",
        "return_class",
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
                    "active_index": "" if record.active_index is None else record.active_index,
                    "phase": record.phase,
                    "phase_role": record.phase_role,
                    "near_floor_count": record.near_floor_count,
                    "h_over_mA": frac_cell(record.h_over_m),
                    "theta_over_mA": frac_cell(record.theta_over_m),
                    "kappa_t": frac_cell(record.kappa_t),
                    "sigma_over_mA": frac_cell(record.sigma_over_m),
                    "cap_member": int(record.cap_member),
                    "target_window": int(record.target_window),
                    "reset_index": "" if record.reset_index is None else record.reset_index,
                    "reset_distance": "" if record.reset_distance is None else record.reset_distance,
                    "reset_type": record.reset_type,
                    "reset_lambda_log2": ""
                    if record.reset_lambda_log2 is None
                    else f"{record.reset_lambda_log2:.17g}",
                    "reset_nlambda_over_k_log2": ""
                    if record.reset_nlambda_over_k_log2 is None
                    else f"{record.reset_nlambda_over_k_log2:.17g}",
                    "parent_ridge_over_mA": frac_cell(record.parent_ridge_over_m),
                    "green_pos_log2": "" if record.green_pos_log2 is None else f"{record.green_pos_log2:.17g}",
                    "green_neg_log2": "" if record.green_neg_log2 is None else f"{record.green_neg_log2:.17g}",
                    "green_net_sign": record.green_net_sign,
                    "green_cancel_ratio": ""
                    if record.green_cancel_ratio is None
                    else f"{record.green_cancel_ratio:.17g}",
                    "green_dom_pos_phase": "" if record.green_dom_pos_phase is None else record.green_dom_pos_phase,
                    "green_dom_pos_log2": ""
                    if record.green_dom_pos_log2 is None
                    else f"{record.green_dom_pos_log2:.17g}",
                    "green_dom_neg_phase": "" if record.green_dom_neg_phase is None else record.green_dom_neg_phase,
                    "green_dom_neg_log2": ""
                    if record.green_dom_neg_log2 is None
                    else f"{record.green_dom_neg_log2:.17g}",
                    "dom_phase_separation": ""
                    if record.dom_phase_separation is None
                    else record.dom_phase_separation,
                    "selector_scope": record.selector_scope,
                    "return_class": record.return_class,
                }
            )


def markdown_summary(records: list[HiddenPressureRow], *, kappa: float, near_factor: float, show: int) -> str:
    """Return a Markdown summary."""
    groups = {
        "all": records,
        "best_near_floor": [record for record in records if record.phase_role == "best_near_floor"],
        "active_index": [record for record in records if record.phase_role == "active_index"],
        "formal_hard": [record for record in records if record.formal_hard],
        "positive_reset": [record for record in records if record.reset_type == "a1_w0"],
        "target_window": [record for record in records if record.target_window],
    }
    lines = [
        "# L5 Hidden-Pressure Ledger",
        "",
        f"AB near-floor set uses `h_A(t) <= {near_factor:g} m_A/n`.",
        f"Target window uses `0 < kappa_t <= {kappa:g}` with `kappa_t=n(m_A-q_t)/m_A`.",
        "",
        "## Summary",
        "",
        (
            "| group | records | hard | cap members | target window | reset types | "
            "kappa_t min/q50/q90/max | h/mA | log2 nLambda/K | parent ridge/mA | "
            "Green cancel | Green signs | selector scopes |"
        ),
        "|---|---:|---:|---:|---:|---|---|---|---|---|---|---|---|",
    ]
    for name, group in groups.items():
        lines.append(
            "| "
            + " | ".join(
                [
                    name,
                    str(len(group)),
                    str(sum(record.formal_hard for record in group)),
                    str(sum(record.cap_member for record in group)),
                    str(sum(record.target_window for record in group)),
                    compact(Counter(record.reset_type for record in group)),
                    profile([fraction_float(record.kappa_t) for record in group]),
                    profile([fraction_float(record.h_over_m) for record in group]),
                    profile([record.reset_nlambda_over_k_log2 for record in group]),
                    profile([fraction_float(record.parent_ridge_over_m) for record in group]),
                    profile([record.green_cancel_ratio for record in group]),
                    compact(Counter(str(record.green_net_sign) for record in group)),
                    compact(Counter(record.selector_scope for record in group)),
                ]
            )
            + " |"
        )

    ordered = sorted(
        records,
        key=lambda record: (
            record.target_window is False,
            -float(record.kappa_t),
            record.phase_role != "best_near_floor",
            record.source,
        ),
    )[:show]
    lines.extend(
        [
            "",
            "## Highest Kappa Rows",
            "",
            (
                "| row | source | role | hard | phase | active | kappa | h/mA | cap | reset | "
                "dist | log2 nL/K | ridge/mA | Green cancel | dom +/- sep | selector | return |"
            ),
            "|---|---|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---|---|",
        ]
    )
    for record in ordered:
        dom = (
            "-"
            if record.green_dom_pos_phase is None or record.green_dom_neg_phase is None
            else f"{record.green_dom_pos_phase}/{record.green_dom_neg_phase}/{record.dom_phase_separation}"
        )
        lines.append(
            "| "
            + " | ".join(
                [
                    record.row,
                    f"`{record.source}`",
                    f"`{record.phase_role}`",
                    str(int(record.formal_hard)),
                    str(record.phase),
                    "" if record.active_index is None else str(record.active_index),
                    f"{float(record.kappa_t):.6g}",
                    f"{float(record.h_over_m):.6g}",
                    str(int(record.cap_member)),
                    f"`{record.reset_type}`",
                    "" if record.reset_distance is None else str(record.reset_distance),
                    ""
                    if record.reset_nlambda_over_k_log2 is None
                    else f"{record.reset_nlambda_over_k_log2:.6g}",
                    "" if record.parent_ridge_over_m is None else f"{float(record.parent_ridge_over_m):.6g}",
                    "" if record.green_cancel_ratio is None else f"{record.green_cancel_ratio:.6g}",
                    dom,
                    f"`{record.selector_scope}`",
                    f"`{record.return_class}`",
                ]
            )
            + " |"
        )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Run the hidden-pressure analyzer."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--kappa", type=float, default=10.0)
    parser.add_argument("--near-factor", type=float, default=10.0)
    parser.add_argument("--show", type=int, default=30)
    parser.add_argument("--output-csv", type=Path)
    args = parser.parse_args()

    if args.kappa <= 0 or args.near_factor <= 0:
        raise SystemExit("--kappa and --near-factor must be positive")
    records = read_rows(tuple(args.csv), kappa=args.kappa, near_factor=args.near_factor)
    if args.output_csv is not None:
        write_csv(args.output_csv, records)
    print(markdown_summary(records, kappa=args.kappa, near_factor=args.near_factor, show=args.show))


if __name__ == "__main__":
    main()
