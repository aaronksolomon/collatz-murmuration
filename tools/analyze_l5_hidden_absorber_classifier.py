"""Classify hidden-absorber repayment paths in L5 cap-residue records."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import math
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.analyze_l5_hidden_pressure_ledger import parse_word, row_context
from tools.probe_l5_centered_corridor import transported_values_at_entrance


@dataclass(frozen=True)
class AbsorberRecord:
    """One ridge repayment classification."""

    source_csv: Path
    row_index: int
    source: str
    formal_hard: bool
    active_index: int | None
    ridge_phase: int
    ridge_over_m: Fraction
    crossing_parent: int | None
    crossing_child: int | None
    crossing_type: str
    distance: int | None
    child_sigma_over_m: Fraction | None
    bucket: str
    positive_recharge_before_active: bool | None
    active_h_status: str
    active_selector_scope: str
    active_return_class: str
    terminal_relation: str


def parse_int(value: str | None) -> int | None:
    """Parse optional integer field."""
    if value is None or value == "":
        return None
    return int(value)


def frac_cell(value: Fraction | None) -> str:
    """Return CSV cell for an optional fraction."""
    if value is None:
        return ""
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def cyclic_steps(length: int, start: int, stop: int) -> list[int]:
    """Return phases from start to stop, excluding stop."""
    distance = (stop - start) % length
    return [(start + offset) % length for offset in range(distance)]


def first_nonpositive_crossing(
    *,
    sigma_values: tuple[Fraction, ...],
    start: int,
) -> tuple[int | None, int | None, int | None]:
    """Return parent, child, and distance for first sigma<=0 after start."""
    length = len(sigma_values)
    if sigma_values[start] <= 0:
        return None, start, 0
    for distance in range(1, length + 1):
        child = (start + distance) % length
        if sigma_values[child] <= 0:
            parent = (child - 1) % length
            return parent, child, distance
    return None, None, None


def has_positive_recharge(
    *,
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
    start: int,
    stop: int,
) -> bool:
    """Return whether a positive recharge mismatch occurs on [start, stop)."""
    for phase in cyclic_steps(len(word), start, stop):
        if ab_word[phase] == 0 and word[phase] == 1:
            return True
    return False


def terminal_relation(*, phase: int | None, suffix_start: int, suffix_stop: int, length: int) -> str:
    """Return a coarse relation between phase and suffix window."""
    if phase is None:
        return "-"
    if suffix_start <= phase < suffix_stop:
        if phase == suffix_start:
            return "suffix_start"
        if phase == suffix_stop - 1:
            return "suffix_terminal"
        return "inside_suffix"
    forward_to_start = (suffix_start - phase) % length
    forward_to_stop = (suffix_stop - phase) % length
    if min(forward_to_start, forward_to_stop) <= 2:
        return "near_suffix_boundary"
    return "outside_suffix"


def classify_crossing(
    *,
    child_sigma: Fraction | None,
    ab_floor: Fraction,
    length: int,
    f: Fraction,
    c: Fraction,
    c0: Fraction,
) -> str:
    """Classify the first nonpositive crossing."""
    if child_sigma is None:
        return "no_crossing"
    cn_floor = -(Fraction(1, 1) - f + c / length) * ab_floor
    c0_floor = -(Fraction(1, 1) - f + c0) * ab_floor
    if child_sigma < cn_floor:
        return "direct_Cn_damage"
    if child_sigma <= c0_floor:
        return "direct_c0_damage"
    if child_sigma <= 0:
        return "absorber_internal"
    return "ridge_survives_reset"


def active_bucket(record: dict[str, str]) -> str:
    """Return existing active cap/H/D3 proxy bucket from source CSV columns."""
    h_status = record.get("harmful_middle_status", "") or "-"
    selector = record.get("selector_scope_status", "") or "-"
    route = record.get("harmful_middle_route", "") or "-"
    cert = record.get("selector_certificate_status", "") or "-"
    if h_status == "empty_h":
        return "active_cap_H_empty"
    if h_status == "prefix_in_h":
        if "l5b" in route or "l5b" in cert:
            return "active_cap_H_nonempty_D3"
        return "active_cap_H_nonempty"
    if selector == "blocked_endpoint_tie":
        return "finite_front_or_tie"
    return "-"


def classify_row(  # noqa: C901
    path: Path,
    row_index: int,
    raw: dict[str, str],
    *,
    eta_ridge: Fraction,
    f: Fraction,
    c: Fraction,
    c0: Fraction,
) -> list[AbsorberRecord]:
    """Return ridge classifications for one cap-residue CSV row."""
    length = int(raw["length"])
    odd_steps = int(raw["odd_steps"])
    context = row_context(length, odd_steps)
    word = parse_word(raw)
    q_base = int(raw["prefix_base_q"])
    suffix_start = int(raw["suffix_start"])
    suffix_stop = int(raw["suffix_stop"])
    q_values = transported_values_at_entrance(word, entrance=suffix_start, x=q_base)
    sigma_values = tuple(q - ab for q, ab in zip(q_values, context.ab_values, strict=True))
    active_index = parse_int(raw.get("active_interval_index"))
    active_proxy = active_bucket(raw)
    ridge_threshold = eta_ridge * context.ab_floor
    records: list[AbsorberRecord] = []
    ridge_phases = {
        phase
        for phase, (ab_bit, word_bit) in enumerate(zip(context.ab_word, word, strict=True))
        if ab_bit == 0 and word_bit == 1
    }
    if active_index is not None and sigma_values[active_index] >= ridge_threshold:
        ridge_phases.add(active_index)
    for ridge_phase in sorted(ridge_phases):
        sigma = sigma_values[ridge_phase]
        if sigma < ridge_threshold:
            continue
        parent, child, distance = first_nonpositive_crossing(sigma_values=sigma_values, start=ridge_phase)
        child_sigma = None if child is None else sigma_values[child]
        bucket = classify_crossing(
            child_sigma=child_sigma,
            ab_floor=context.ab_floor,
            length=length,
            f=f,
            c=c,
            c0=c0,
        )
        crossing_type = "-"
        if parent is not None:
            crossing_type = f"a{context.ab_word[parent]}_w{word[parent]}"
        if bucket == "absorber_internal" and child is not None:
            relation = terminal_relation(phase=child, suffix_start=suffix_start, suffix_stop=suffix_stop, length=length)
            if relation in {"suffix_terminal", "near_suffix_boundary"}:
                bucket = "terminal_absorber"
            elif active_index is not None and child != active_index:
                recharge = has_positive_recharge(
                    word=word,
                    ab_word=context.ab_word,
                    start=child,
                    stop=active_index,
                )
                if recharge:
                    bucket = "positive_recharge_before_cap"
                elif active_proxy != "-":
                    bucket = active_proxy
        elif bucket == "ridge_survives_reset":
            relation = terminal_relation(phase=child, suffix_start=suffix_start, suffix_stop=suffix_stop, length=length)
        else:
            relation = terminal_relation(phase=child, suffix_start=suffix_start, suffix_stop=suffix_stop, length=length)
        recharge_flag = None
        if child is not None and active_index is not None:
            recharge_flag = has_positive_recharge(
                word=word,
                ab_word=context.ab_word,
                start=child,
                stop=active_index,
            )
        records.append(
            AbsorberRecord(
                source_csv=path,
                row_index=row_index,
                source=raw["source"],
                formal_hard=raw.get("formal_hard_band_pass") == "1",
                active_index=active_index,
                ridge_phase=ridge_phase,
                ridge_over_m=sigma / context.ab_floor,
                crossing_parent=parent,
                crossing_child=child,
                crossing_type=crossing_type,
                distance=distance,
                child_sigma_over_m=None if child_sigma is None else child_sigma / context.ab_floor,
                bucket=bucket,
                positive_recharge_before_active=recharge_flag,
                active_h_status=raw.get("harmful_middle_status", "") or "-",
                active_selector_scope=raw.get("selector_scope_status", "") or "-",
                active_return_class=raw.get("return_class", "") or "-",
                terminal_relation=relation,
            )
        )
    return records


def profile(values: list[float]) -> str:
    """Return min/q50/q90/max."""
    finite = sorted(value for value in values if math.isfinite(value))
    if not finite:
        return "-"
    q50 = finite[len(finite) // 2]
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]:.6g}/{q50:.6g}/{q90:.6g}/{finite[-1]:.6g}"


def compact(counter: Counter[str], *, top: int = 10) -> str:
    """Format compact counter."""
    if not counter:
        return "-"
    return ", ".join(f"`{key}`={value}" for key, value in counter.most_common(top))


def write_csv(path: Path, records: list[AbsorberRecord]) -> None:
    """Write detailed classifications."""
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "source_csv",
                "row_index",
                "source",
                "formal_hard",
                "active_index",
                "ridge_phase",
                "ridge_over_mA",
                "crossing_parent",
                "crossing_child",
                "crossing_type",
                "distance",
                "child_sigma_over_mA",
                "bucket",
                "positive_recharge_before_active",
                "active_h_status",
                "active_selector_scope",
                "active_return_class",
                "terminal_relation",
            ],
        )
        writer.writeheader()
        for record in records:
            writer.writerow(
                {
                    "source_csv": record.source_csv,
                    "row_index": record.row_index,
                    "source": record.source,
                    "formal_hard": int(record.formal_hard),
                    "active_index": "" if record.active_index is None else record.active_index,
                    "ridge_phase": record.ridge_phase,
                    "ridge_over_mA": frac_cell(record.ridge_over_m),
                    "crossing_parent": "" if record.crossing_parent is None else record.crossing_parent,
                    "crossing_child": "" if record.crossing_child is None else record.crossing_child,
                    "crossing_type": record.crossing_type,
                    "distance": "" if record.distance is None else record.distance,
                    "child_sigma_over_mA": frac_cell(record.child_sigma_over_m),
                    "bucket": record.bucket,
                    "positive_recharge_before_active": ""
                    if record.positive_recharge_before_active is None
                    else int(record.positive_recharge_before_active),
                    "active_h_status": record.active_h_status,
                    "active_selector_scope": record.active_selector_scope,
                    "active_return_class": record.active_return_class,
                    "terminal_relation": record.terminal_relation,
                }
            )


def write_markdown(records: list[AbsorberRecord], *, args: argparse.Namespace) -> str:
    """Return markdown summary."""
    buckets = Counter(record.bucket for record in records)
    crossing_types = Counter(record.crossing_type for record in records)
    terminal = Counter(record.terminal_relation for record in records)
    hard = [record for record in records if record.formal_hard]
    interesting = sorted(
        records,
        key=lambda record: (
            record.bucket not in {"absorber_internal", "positive_recharge_before_cap"},
            -float(record.ridge_over_m),
            record.distance or 10**9,
        ),
    )[: args.show]
    lines = [
        "# L5 Hidden-Absorber Classifier",
        "",
        f"Ridge threshold: `(q_i-X_A(i))/m_A >= {args.eta_ridge}`.",
        f"Hard-band constants: `f={args.f}`, `C={args.c}`, `c0={args.c0}`.",
        "",
        "## Summary",
        "",
        f"- ridge records: `{len(records)}`",
        f"- formal-hard ridge records: `{len(hard)}`",
        f"- buckets: {compact(buckets)}",
        f"- crossing types: {compact(crossing_types)}",
        f"- terminal relation: {compact(terminal)}",
        f"- ridge/mA profile: {profile([float(record.ridge_over_m) for record in records])}",
        "- child sigma/mA profile: "
        f"{profile([float(record.child_sigma_over_m) for record in records if record.child_sigma_over_m is not None])}",
        "",
        "## Selected Records",
        "",
        "| source | hard | ridge phase | ridge/mA | crossing | type | dist | child sigma/mA | bucket | "
        "active labels | terminal |",
        "|---|---:|---:|---:|---:|---|---:|---:|---|---|---|",
    ]
    for record in interesting:
        active_labels = f"{record.active_h_status}/{record.active_selector_scope}/{record.active_return_class}"
        lines.append(
            "| "
            + " | ".join(
                [
                    f"`{record.source}`",
                    "1" if record.formal_hard else "0",
                    str(record.ridge_phase),
                    f"{float(record.ridge_over_m):.6g}",
                    "" if record.crossing_child is None else str(record.crossing_child),
                    f"`{record.crossing_type}`",
                    "" if record.distance is None else str(record.distance),
                    "" if record.child_sigma_over_m is None else f"{float(record.child_sigma_over_m):.6g}",
                    f"`{record.bucket}`",
                    f"`{active_labels}`",
                    f"`{record.terminal_relation}`",
                ]
            )
            + " |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    """Run CLI."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--eta-ridge", type=Fraction, default=Fraction(1, 1))
    parser.add_argument("--f", type=Fraction, default=Fraction(3, 20))
    parser.add_argument("--c", type=Fraction, default=Fraction(10, 1))
    parser.add_argument("--c0", type=Fraction, default=Fraction(1, 100))
    parser.add_argument("--show", type=int, default=30)
    parser.add_argument("--output-csv", type=Path)
    args = parser.parse_args()

    records: list[AbsorberRecord] = []
    for path in args.csv:
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for row_index, raw in enumerate(reader):
                records.extend(
                    classify_row(
                        path,
                        row_index,
                        raw,
                        eta_ridge=args.eta_ridge,
                        f=args.f,
                        c=args.c,
                        c0=args.c0,
                    )
                )
    if args.output_csv is not None:
        write_csv(args.output_csv, records)
    print(write_markdown(records, args=args))


if __name__ == "__main__":
    main()
