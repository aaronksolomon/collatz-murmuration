"""Analyze exact first-downcrossing intervals for the L5 active-cell branch."""

# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import asdict, dataclass
from fractions import Fraction
from math import isfinite
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_high_suffix_escape import (
    fraction_to_float,
    integer_shadow_values,
    parse_word,
    prefix_multipliers,
)
from tools.probe_l5_ridge_basin import (
    ceil_fraction,
    cyclic_segment_multiplier,
    floor_fraction,
    residue_hits_interval,
)


@dataclass(frozen=True)
class DowncrossingRecord:
    """One exact first-downcrossing interval diagnostic."""

    source_csv: str
    row: str
    start: int
    suffix_start: int
    suffix_stop: int
    suffix_length: int
    suffix_modulus: int
    r_arg: int
    r_side: str
    r_offset: int
    r_branch: int
    r_equals_s_out: bool
    s_j_arg: int
    s_out_arg: int
    lambda_arg: int
    earlier_arg: int | None
    strict_source: str
    first_x: int
    last_x: int
    integer_count: int
    q_p_hit: bool
    q_p_minus_last: int
    low_prefix_hit_count: int
    first_low_prefix_x: int | None
    suffix_hit_count: int
    first_suffix_x: int | None
    last_below_suffix_modulus: bool
    long_singleton_valid: bool
    arithmetic_singleton_kill: bool
    arithmetic_progression_kill: bool
    gamma_r: float
    gamma_minus_u: float
    lambda_minus_upper: float
    transport_kill: bool
    contact_height_margin: float
    contact_height_kill: bool
    q_p_over_ab_floor: float
    upper_over_ab_floor: float
    q_p_minus_upper_over_ab_floor: float
    actual_r_over_ab_floor: float
    actual_r_scale_margin: float
    q_min_over_ab_floor: float
    suffix_min_q_over_ab_floor: float
    high_suffix_escape: bool
    scale_gate_pass: bool
    interval_width_over_modulus: float


def profile_float(values: list[float]) -> str:
    """Return min/q50/top for finite floats."""
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return "-"
    return f"{finite[0]:.6g}/{median(finite):.6g}/{finite[-1]:.6g}"


def profile_int(values: list[int]) -> str:
    """Return min/q50/top for integers."""
    if not values:
        return "-"
    ordered = sorted(values)
    return f"{ordered[0]}/{int(median(ordered))}/{ordered[-1]}"


def common(counter: Counter[object], limit: int) -> str:
    """Format common values compactly."""
    if not counter:
        return "-"
    return ", ".join(f"`{key}`:{count}" for key, count in counter.most_common(limit))


def side(index: int, suffix_start: int, suffix_stop: int) -> str:
    """Classify an outside index."""
    if index < suffix_start:
        return "pre"
    if index >= suffix_stop:
        return "post"
    return "suffix"


def score_row(
    row: dict[str, str],
    *,
    source_csv: Path,
    floor_gate: Fraction,
    centered_epsilon: Fraction,
    scale_u: Fraction,
) -> list[DowncrossingRecord]:
    """Score every possible outside first downcrossing for one bad interval row."""
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    suffix_start = int(row["suffix_start"])
    suffix_stop = int(row["suffix_stop"])
    suffix_length = int(row["suffix_length"])
    suffix_modulus = int(row["suffix_modulus"])
    start = int(row["start"])
    q_b = int(row["q_b"])
    q_p = int(row["prefix_base_q_p"])
    suffix_residue = int(row["suffix_residue_r2"])
    prefix_low_positive = bool(int(row["prefix_low_residue_positive"]))
    q_min_over_ab_floor = float(row["q_min_over_ab_floor"])
    suffix_min_q_over_ab_floor = float(row["suffix_min_q_over_ab_floor"])
    high_suffix_escape = bool(int(row["high_suffix_escape"]))
    scale_gate_pass = bool(int(row["scale_gate_pass"]))
    word = parse_word(row["word"])
    profile = cyclic_cocycle_profile(word)
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    shadow = integer_shadow_values(start, word)[:-1]
    multipliers = prefix_multipliers(word)[:-1]
    prefix = multipliers + (profile.linear_part,)
    heights = tuple((value - ab_floor) / ab_floor for value in ab_profile.fixed_points)

    def product_to_entrance(index: int) -> Fraction:
        return cyclic_segment_multiplier(
            prefix,
            linear_part=profile.linear_part,
            start=index,
            stop=suffix_start,
        )

    def m_value(index: int, threshold: Fraction) -> Fraction:
        return Fraction(q_b, 1) + product_to_entrance(index) * (threshold * ab_floor - Fraction(shadow[index], 1))

    def q_value(index: int, entrance: Fraction) -> Fraction:
        return (Fraction(shadow[index], 1) + Fraction(entrance - q_b, 1) / product_to_entrance(index)) / ab_floor

    suffix_indices = tuple(range(suffix_start, suffix_stop))
    outside_order = tuple(range(suffix_stop, length)) + tuple(range(0, suffix_start))
    suffix_terms = tuple((index, m_value(index, scale_u)) for index in suffix_indices)
    s_j_arg, s_j_u = max(suffix_terms, key=lambda item: item[1])
    out_u_terms = tuple((index, m_value(index, scale_u)) for index in outside_order)
    s_out_arg, _s_out_u = max(out_u_terms, key=lambda item: item[1])
    lambda_terms = tuple(
        (
            index,
            m_value(index, floor_gate + heights[index] - centered_epsilon),
        )
        for index in outside_order
    )
    lambda_arg, lambda_out = max(lambda_terms, key=lambda item: item[1])

    records: list[DowncrossingRecord] = []
    for offset, r_arg in enumerate(outside_order):
        earlier = outside_order[:offset]
        earlier_terms = tuple((index, m_value(index, scale_u)) for index in earlier)
        if earlier_terms:
            earlier_arg, earlier_max = max(earlier_terms, key=lambda item: item[1])
        else:
            earlier_arg = None
            earlier_max = None
        half_r = m_value(r_arg, scale_u / 2)
        upper = m_value(r_arg, scale_u)
        strict_terms: list[tuple[str, int | None, Fraction]] = [("suffix", s_j_arg, s_j_u)]
        if earlier_max is not None:
            strict_terms.append(("earlier", earlier_arg, earlier_max))
        strict_terms.append(("half", r_arg, half_r))
        strict_source, _strict_arg, strict_lower = max(strict_terms, key=lambda item: item[2])
        first_x = max(floor_fraction(strict_lower) + 1, ceil_fraction(lambda_out))
        last_x = floor_fraction(upper)
        integer_count = max(0, last_x - first_x + 1)
        q_p_hit = first_x <= q_p <= last_x
        low_prefix_hit_count, first_low_prefix_x = residue_hits_interval(
            residue=q_p,
            modulus=suffix_modulus,
            first=first_x,
            last=last_x,
        )
        suffix_hit_count, first_suffix_x = residue_hits_interval(
            residue=suffix_residue,
            modulus=suffix_modulus,
            first=first_x,
            last=last_x,
        )
        last_below_suffix_modulus = last_x < suffix_modulus
        long_singleton_valid = prefix_low_positive and last_below_suffix_modulus
        gamma_r_exact = q_value(r_arg, lambda_out)
        gamma_minus_u_exact = gamma_r_exact - scale_u
        lambda_minus_upper_exact = lambda_out - upper
        contact_height_margin_exact = floor_gate + heights[r_arg] - centered_epsilon - scale_u
        actual_r_exact = q_value(r_arg, Fraction(q_p, 1))
        actual_r_scale_margin_exact = actual_r_exact - scale_u
        q_p_minus_upper_exact = Fraction(q_p, 1) - upper
        records.append(
            DowncrossingRecord(
                source_csv=str(source_csv),
                row=f"({length},{odd_steps})",
                start=start,
                suffix_start=suffix_start,
                suffix_stop=suffix_stop,
                suffix_length=suffix_length,
                suffix_modulus=suffix_modulus,
                r_arg=r_arg,
                r_side=side(r_arg, suffix_start, suffix_stop),
                r_offset=offset,
                r_branch=word[(r_arg - 1) % length],
                r_equals_s_out=r_arg == s_out_arg,
                s_j_arg=s_j_arg,
                s_out_arg=s_out_arg,
                lambda_arg=lambda_arg,
                earlier_arg=earlier_arg,
                strict_source=strict_source,
                first_x=first_x,
                last_x=last_x,
                integer_count=integer_count,
                q_p_hit=q_p_hit,
                q_p_minus_last=q_p - last_x,
                low_prefix_hit_count=low_prefix_hit_count,
                first_low_prefix_x=first_low_prefix_x,
                suffix_hit_count=suffix_hit_count,
                first_suffix_x=first_suffix_x,
                last_below_suffix_modulus=last_below_suffix_modulus,
                long_singleton_valid=long_singleton_valid,
                arithmetic_singleton_kill=long_singleton_valid and not q_p_hit,
                arithmetic_progression_kill=low_prefix_hit_count == 0,
                gamma_r=fraction_to_float(gamma_r_exact),
                gamma_minus_u=fraction_to_float(gamma_minus_u_exact),
                lambda_minus_upper=fraction_to_float(lambda_minus_upper_exact),
                transport_kill=gamma_r_exact > scale_u,
                contact_height_margin=fraction_to_float(contact_height_margin_exact),
                contact_height_kill=contact_height_margin_exact > 0,
                q_p_over_ab_floor=fraction_to_float(Fraction(q_p, 1) / ab_floor),
                upper_over_ab_floor=fraction_to_float(upper / ab_floor),
                q_p_minus_upper_over_ab_floor=fraction_to_float(q_p_minus_upper_exact / ab_floor),
                actual_r_over_ab_floor=fraction_to_float(actual_r_exact),
                actual_r_scale_margin=fraction_to_float(actual_r_scale_margin_exact),
                q_min_over_ab_floor=q_min_over_ab_floor,
                suffix_min_q_over_ab_floor=suffix_min_q_over_ab_floor,
                high_suffix_escape=high_suffix_escape,
                scale_gate_pass=scale_gate_pass,
                interval_width_over_modulus=integer_count / suffix_modulus,
            )
        )
    return records


def read_records(
    path: Path,
    *,
    floor_gate: Fraction,
    centered_scaled_gate: Fraction,
    scale_u: Fraction,
) -> list[DowncrossingRecord]:
    """Read a ridge-basin CSV and return per-downcrossing records."""
    with path.open() as handle:
        rows = [row for row in csv.DictReader(handle) if int(row["bad_integer_count"]) > 0]
    records: list[DowncrossingRecord] = []
    for row in rows:
        row_epsilon = centered_scaled_gate / int(row["length"])
        records.extend(
            score_row(
                row,
                source_csv=path,
                floor_gate=floor_gate,
                centered_epsilon=row_epsilon,
                scale_u=scale_u,
            )
        )
    return records


def summarize(path: Path, records: list[DowncrossingRecord], *, top: int) -> None:
    """Print a Markdown summary for one source file."""
    nonempty = [item for item in records if item.integer_count > 0]
    print(f"## `{path}`")
    print()
    print(f"- downcrossing candidates: `{len(records)}`")
    print(f"- nonempty integer `I_r`: `{len(nonempty)}`")
    print(f"- nonempty sides: {common(Counter(item.r_side for item in nonempty), top)}")
    print(f"- nonempty branches: {common(Counter(item.r_branch for item in nonempty), top)}")
    print(f"- nonempty `r=S_out`: `{sum(item.r_equals_s_out for item in nonempty)}`")
    print(f"- nonempty transport kills: `{sum(item.transport_kill for item in nonempty)}`")
    print(f"- nonempty contact-height kills: `{sum(item.contact_height_kill for item in nonempty)}`")
    print(f"- nonempty `Q_p` hits: `{sum(item.q_p_hit for item in nonempty)}`")
    print(f"- nonempty low-prefix progression hits: `{sum(item.low_prefix_hit_count for item in nonempty)}`")
    print(f"- nonempty suffix-residue progression hits: `{sum(item.suffix_hit_count for item in nonempty)}`")
    print(f"- nonempty long-singleton valid: `{sum(item.long_singleton_valid for item in nonempty)}`")
    print(f"- nonempty arithmetic singleton kills: `{sum(item.arithmetic_singleton_kill for item in nonempty)}`")
    print(f"- nonempty arithmetic progression kills: `{sum(item.arithmetic_progression_kill for item in nonempty)}`")
    print(f"- nonempty interval count min/q50/top: `{profile_int([item.integer_count for item in nonempty])}`")
    print(f"- nonempty `q_p-last` min/q50/top: `{profile_int([item.q_p_minus_last for item in nonempty])}`")
    print(f"- nonempty `Gamma_r` min/q50/top: `{profile_float([item.gamma_r for item in nonempty])}`")
    print(f"- nonempty `Gamma_r-U` min/q50/top: `{profile_float([item.gamma_minus_u for item in nonempty])}`")
    print(f"- nonempty `Q_p/m_A` min/q50/top: `{profile_float([item.q_p_over_ab_floor for item in nonempty])}`")
    print(f"- nonempty `M_r(U)/m_A` min/q50/top: `{profile_float([item.upper_over_ab_floor for item in nonempty])}`")
    print(
        f"- nonempty `(Q_p-M_r(U))/m_A` min/q50/top: "
        f"`{profile_float([item.q_p_minus_upper_over_ab_floor for item in nonempty])}`"
    )
    print(
        f"- nonempty actual `q_r(Q_p)/m_A-U` min/q50/top: "
        f"`{profile_float([item.actual_r_scale_margin for item in nonempty])}`"
    )
    print(f"- nonempty source scale-gate pass: `{sum(item.scale_gate_pass for item in nonempty)}`")
    print(
        f"- nonempty contact margin min/q50/top: `{profile_float([item.contact_height_margin for item in nonempty])}`"
    )
    print(
        f"- common `(S_J,r,S_out,Lambda)`: "
        f"{common(Counter((item.s_j_arg, item.r_arg, item.s_out_arg, item.lambda_arg) for item in nonempty), top)}"
    )
    print()


def write_csv(path: Path, records: list[DowncrossingRecord], *, emit_all: bool) -> None:
    """Write detailed diagnostics."""
    selected = records if emit_all else [item for item in records if item.integer_count > 0]
    if not selected:
        return
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(asdict(selected[0]).keys()))
        writer.writeheader()
        for record in selected:
            writer.writerow(asdict(record))


def main() -> None:
    """Run the first-downcrossing analyzer."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--floor-gate", type=str, default="0.15")
    parser.add_argument("--centered-scaled-gate", type=str, default="10")
    parser.add_argument("--scale-u", type=str, default="1")
    parser.add_argument("--emit-csv", type=Path)
    parser.add_argument("--emit-all", action="store_true")
    parser.add_argument("--top", type=int, default=8)
    args = parser.parse_args()

    floor_gate = Fraction(args.floor_gate)
    centered_scaled_gate = Fraction(args.centered_scaled_gate)
    scale_u = Fraction(args.scale_u)
    all_records: list[DowncrossingRecord] = []
    print("# L5 First-Downcrossing Diagnostics")
    print()
    for path in args.csv:
        records = read_records(
            path,
            floor_gate=floor_gate,
            centered_scaled_gate=centered_scaled_gate,
            scale_u=scale_u,
        )
        all_records.extend(records)
        summarize(path, records, top=args.top)
    if args.emit_csv is not None:
        write_csv(args.emit_csv, all_records, emit_all=args.emit_all)


if __name__ == "__main__":
    main()
