"""Probe the one-cone plus Archimedean-distance L5 target.

At the global trough, the local L5 lemma gives a positive child congruence.
The same first positive mismatch gives an Archimedean pullback interval:

    A_t - B <= q_t < A_t,

where B = m_A + epsilon*m_A - min(q).  This diagnostic pulls that interval
back to the entrance and counts whether the positive child residue class hits
it.

Current data does not sample the theorem hard band.  This is a formulation
probe for whether the one-contact cone plus distance target is plausible.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_high_suffix_escape import integer_shadow_values, parse_word, prefix_multipliers
from tools.probe_l5_ridge_basin import (
    ceil_fraction,
    cyclic_segment_multiplier,
    fraction_to_float,
)


@dataclass(frozen=True)
class OneConeRecord:
    """One global-trough cone plus distance record."""

    row: tuple[int, int]
    source_csv: str
    start_value: int
    q_b: int
    min_arg: int
    first_mismatch_distance: int | None
    first_mismatch_event: str
    mismatch_arg: int | None
    cone_bits: int | None
    b_over_ab_floor: float
    delta_over_ab_floor: float | None
    overspend_over_ab_floor: float | None
    critical_width_over_ab_floor: float | None
    t_lattice_modulus_bits: int | None
    t_gap_over_ab_floor: float | None
    t_gap_over_b: float | None
    t_gap_minus_b_over_ab_floor: float | None
    t_gap_matches_pullback_gap: bool | None
    parity_only_gap_over_ab_floor: float | None
    actual_over_parity_only_gap: float | None
    actual_minus_parity_only_gap_over_ab_floor: float | None
    global_low_credit: bool
    arch_interval_count: int
    arch_interval_hits: int
    nearest_lattice_gap: int | None
    nearest_lattice_gap_bits: int | None
    q_b_in_arch_interval: bool
    q_b_interval_side: str
    bad_interval_nonempty: bool
    high_suffix_escape: bool
    scale_gate_pass: bool
    hard_band_pass: bool


def parse_bool(value: str) -> bool:
    """Parse bools from L5 probe CSVs."""
    return value in {"1", "True", "true"}


def event_label(bit: int, ab_bit: int) -> str:
    """Return mismatch label."""
    return f"{bit}{ab_bit}"


def cyclic_distance(start: int, stop: int, length: int) -> int:
    """Return forward cyclic distance from start to stop."""
    return (stop - start) % length


def cyclic_segment(word: tuple[int, ...], *, start: int, stop: int) -> tuple[int, ...]:
    """Return cyclic segment from ``start`` up to but not including ``stop``."""
    if start <= stop:
        return word[start:stop]
    return word[start:] + word[:stop]


def first_mismatch(
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
    *,
    start: int,
) -> tuple[int | None, str, int | None]:
    """Return first mismatch distance, event, and index."""
    length = len(word)
    for distance in range(length):
        index = (start + distance) % length
        if word[index] != ab_word[index]:
            return distance, event_label(word[index], ab_word[index]), index
    return None, "none", None


def ceil_div(numerator: int, denominator: int) -> int:
    """Return ceil(numerator / denominator)."""
    return -((-numerator) // denominator)


def residue_hits_interval(
    *,
    residue: int,
    modulus: int,
    first: int,
    last: int,
) -> int:
    """Count integers in [first,last] congruent to residue modulo modulus."""
    if first > last:
        return 0
    residue %= modulus
    first_k = ceil_div(first - residue, modulus)
    last_k = (last - residue) // modulus
    if first_k > last_k:
        return 0
    return last_k - first_k + 1


def nearest_residue_gap(
    *,
    residue: int,
    modulus: int,
    first: int,
    last: int,
) -> int | None:
    """Return integer distance from interval to nearest residue representative."""
    if first > last:
        return None
    residue %= modulus
    below_k = (first - residue) // modulus
    candidates = [residue + below_k * modulus, residue + (below_k + 1) * modulus]
    gaps = []
    for candidate in candidates:
        if first <= candidate <= last:
            return 0
        if candidate < first:
            gaps.append(first - candidate)
        else:
            gaps.append(candidate - last)
    return min(gaps)


def int_profile(values: list[int | None]) -> str:
    """Return min/q50/q90/max profile for optional ints."""
    finite = sorted(value for value in values if value is not None)
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]}/{median(finite):.1f}/{q90}/{finite[-1]}"


def float_profile(values: list[float | None]) -> str:
    """Return min/q50/q90/max profile for optional floats."""
    finite = sorted(value for value in values if value is not None)
    if not finite:
        return "-"
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]:.4f}/{median(finite):.4f}/{q90:.4f}/{finite[-1]:.4f}"


def score_row(
    row: dict[str, str],
    *,
    source_csv: Path,
    centered_scaled: Fraction,
) -> OneConeRecord:
    """Score one row."""
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    suffix_start = int(row["suffix_start"])
    start_value = int(row["start"])
    q_b = int(row["q_b"])
    if len(word) != length or sum(word) != odd_steps:
        raise ValueError("word row does not match length/odd_steps")

    epsilon = centered_scaled / length
    ab_word = tuple(uniform_ab_parity_vector(length, odd_steps))
    ab_profile = cyclic_cocycle_profile(ab_word)
    ab_floor = ab_profile.floor_coordinate
    ab_values = ab_profile.fixed_points
    shadows = tuple(Fraction(value, 1) for value in integer_shadow_values(start_value, word)[:-1])
    q_min = min(shadows)
    min_arg = shadows.index(q_min)
    b_value = ab_floor + epsilon * ab_floor - q_min
    b_over = b_value / ab_floor
    ab_height_min = (ab_values[min_arg] - ab_floor) / ab_floor
    global_low_credit = b_value >= 0 and 0 <= epsilon * ab_floor - (ab_values[min_arg] - ab_floor) <= b_value
    scale_gate_pass = parse_bool(row["scale_gate_pass"])
    hard_band_pass = scale_gate_pass and 0 <= b_over <= 3 * epsilon

    first_distance, first_event, mismatch_arg = first_mismatch(word, ab_word, start=min_arg)
    cone_bits: int | None = None
    delta_over: float | None = None
    overspend_over: float | None = None
    critical_width_over: float | None = None
    t_lattice_modulus_bits: int | None = None
    t_gap_over: float | None = None
    t_gap_over_b: float | None = None
    t_gap_minus_b_over: float | None = None
    t_gap_matches_pullback_gap: bool | None = None
    parity_only_gap_over: float | None = None
    actual_over_parity_only_gap: float | None = None
    actual_minus_parity_only_gap_over: float | None = None
    arch_interval_count = 0
    arch_interval_hits = 0
    nearest_gap: int | None = None
    q_b_in_arch_interval = False
    q_b_interval_side = "none"

    if first_distance is not None and first_event == "10" and mismatch_arg is not None and b_value > 0:
        cone_bits = cyclic_distance(suffix_start, min_arg, length) + first_distance + 1
        modulus = 1 << cone_bits
        multipliers = prefix_multipliers(word)[:-1]
        product = cyclic_segment_multiplier(
            multipliers + (ab_profile.linear_part,),
            linear_part=ab_profile.linear_part,
            start=mismatch_arg,
            stop=suffix_start,
        )
        offset = Fraction(q_b, 1) - product * shadows[mismatch_arg]
        lower = offset + product * (ab_values[mismatch_arg] - b_value)
        upper = offset + product * ab_values[mismatch_arg]
        first_x = ceil_fraction(lower)
        last_x = ceil_fraction(upper) - 1
        residue = q_b % modulus
        best_below_upper = residue + ((last_x - residue) // modulus) * modulus
        critical_width = (upper - best_below_upper) / product
        odd_count_to_t = sum(cyclic_segment(word, start=suffix_start, stop=mismatch_arg))
        t_modulus = 2 * 3**odd_count_to_t
        t_lattice_modulus_bits = t_modulus.bit_length()
        denominator = ab_profile.denominator
        rho_ab_t = ab_values[mismatch_arg] * denominator
        if rho_ab_t.denominator != 1:
            raise ValueError("AB denominator did not clear AB coordinate")
        rho_ab_t_int = rho_ab_t.numerator
        q_t_fraction = shadows[mismatch_arg]
        if q_t_fraction.denominator != 1:
            raise ValueError("integer shadow was not integral")
        q_t_int = q_t_fraction.numerator
        max_y_below = (rho_ab_t_int - 1) // denominator
        t_residue = q_t_int % t_modulus
        nearest_y_below = t_residue + ((max_y_below - t_residue) // t_modulus) * t_modulus
        t_gap_width = Fraction(rho_ab_t_int - denominator * nearest_y_below, denominator)
        t_gap_over = fraction_to_float(t_gap_width / ab_floor)
        t_gap_over_b = fraction_to_float(t_gap_width / b_value)
        t_gap_minus_b_over = fraction_to_float((t_gap_width - b_value) / ab_floor)
        t_gap_matches_pullback_gap = t_gap_width == critical_width
        parity_only_y = max_y_below if max_y_below % 2 else max_y_below - 1
        parity_only_gap = Fraction(rho_ab_t_int - denominator * parity_only_y, denominator)
        parity_only_gap_over = fraction_to_float(parity_only_gap / ab_floor)
        actual_over_parity_only_gap = fraction_to_float(t_gap_width / parity_only_gap)
        actual_minus_parity_only_gap_over = fraction_to_float((t_gap_width - parity_only_gap) / ab_floor)
        arch_interval_count = max(0, last_x - first_x + 1)
        arch_interval_hits = residue_hits_interval(
            residue=residue,
            modulus=modulus,
            first=first_x,
            last=last_x,
        )
        nearest_gap = nearest_residue_gap(
            residue=q_b,
            modulus=modulus,
            first=first_x,
            last=last_x,
        )
        q_b_in_arch_interval = first_x <= q_b <= last_x
        if q_b < first_x:
            q_b_interval_side = "below"
        elif q_b > last_x:
            q_b_interval_side = "above"
        else:
            q_b_interval_side = "inside"
        delta = ab_values[mismatch_arg] - shadows[mismatch_arg]
        delta_over = fraction_to_float(delta / ab_floor)
        overspend_over = fraction_to_float((delta - b_value) / ab_floor)
        critical_width_over = fraction_to_float(critical_width / ab_floor)

    return OneConeRecord(
        row=(length, odd_steps),
        source_csv=str(source_csv),
        start_value=start_value,
        q_b=q_b,
        min_arg=min_arg,
        first_mismatch_distance=first_distance,
        first_mismatch_event=first_event,
        mismatch_arg=mismatch_arg,
        cone_bits=cone_bits,
        b_over_ab_floor=fraction_to_float(b_over),
        delta_over_ab_floor=delta_over,
        overspend_over_ab_floor=overspend_over,
        critical_width_over_ab_floor=critical_width_over,
        t_lattice_modulus_bits=t_lattice_modulus_bits,
        t_gap_over_ab_floor=t_gap_over,
        t_gap_over_b=t_gap_over_b,
        t_gap_minus_b_over_ab_floor=t_gap_minus_b_over,
        t_gap_matches_pullback_gap=t_gap_matches_pullback_gap,
        parity_only_gap_over_ab_floor=parity_only_gap_over,
        actual_over_parity_only_gap=actual_over_parity_only_gap,
        actual_minus_parity_only_gap_over_ab_floor=actual_minus_parity_only_gap_over,
        global_low_credit=global_low_credit and ab_height_min <= epsilon,
        arch_interval_count=arch_interval_count,
        arch_interval_hits=arch_interval_hits,
        nearest_lattice_gap=nearest_gap,
        nearest_lattice_gap_bits=nearest_gap.bit_length() if nearest_gap is not None else None,
        q_b_in_arch_interval=q_b_in_arch_interval,
        q_b_interval_side=q_b_interval_side,
        bad_interval_nonempty=parse_bool(row["bad_interval_nonempty"]),
        high_suffix_escape=parse_bool(row["high_suffix_escape"]),
        scale_gate_pass=scale_gate_pass,
        hard_band_pass=hard_band_pass,
    )


def read_records(paths: tuple[Path, ...], *, centered_scaled: Fraction) -> list[OneConeRecord]:
    """Read all records."""
    records: list[OneConeRecord] = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                records.append(score_row(row, source_csv=path, centered_scaled=centered_scaled))
    return records


def groups(records: list[OneConeRecord]) -> dict[str, list[OneConeRecord]]:
    """Return standard groups."""
    return {
        "all": records,
        "positive_child": [record for record in records if record.first_mismatch_event == "10"],
        "global_low_credit": [record for record in records if record.global_low_credit],
        "bad_interval": [record for record in records if record.bad_interval_nonempty],
        "bad_positive_child": [
            record for record in records if record.bad_interval_nonempty and record.first_mismatch_event == "10"
        ],
        "arch_hits": [record for record in records if record.arch_interval_hits > 0],
        "hard_band": [record for record in records if record.hard_band_pass],
    }


def summarize(paths: tuple[Path, ...], records: list[OneConeRecord]) -> str:
    """Return Markdown summary."""
    standard_groups = groups(records)
    lines = [
        "# L5 One-Cone Distance Probe",
        "",
        "This pulls the first-positive small-delta interval back to the entrance and",
        "counts hits of the global-trough positive child cone.",
        "",
        "Input files:",
        *[f"- `{path}`" for path in paths],
        "",
        "| group | records | first events | B/m_A | delta/m_A | cone bits | "
        "t-mod bits | interval count | cone hits | nearest gap bits | side counts | "
        "B*/m_A | Delta/Dm_A | parity gap/m_A | actual/parity | Delta/DB | "
        "(Delta/D-B)/m_A | overspend/m_A | gap identity |",
        "|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for name, group in standard_groups.items():
        counts = Counter(record.first_mismatch_event for record in group)
        events = ", ".join(f"`{key}`={value}" for key, value in counts.most_common()) or "-"
        sides = Counter(record.q_b_interval_side for record in group)
        side_counts = ", ".join(f"`{key}`={value}" for key, value in sides.most_common()) or "-"
        lines.append(
            "| "
            + " | ".join(
                [
                    name,
                    str(len(group)),
                    events,
                    float_profile([record.b_over_ab_floor for record in group]),
                    float_profile([record.delta_over_ab_floor for record in group]),
                    int_profile([record.cone_bits for record in group]),
                    int_profile([record.t_lattice_modulus_bits for record in group]),
                    int_profile([record.arch_interval_count for record in group]),
                    int_profile([record.arch_interval_hits for record in group]),
                    int_profile([record.nearest_lattice_gap_bits for record in group]),
                    side_counts,
                    float_profile([record.critical_width_over_ab_floor for record in group]),
                    float_profile([record.t_gap_over_ab_floor for record in group]),
                    float_profile([record.parity_only_gap_over_ab_floor for record in group]),
                    float_profile([record.actual_over_parity_only_gap for record in group]),
                    float_profile([record.t_gap_over_b for record in group]),
                    float_profile([record.t_gap_minus_b_over_ab_floor for record in group]),
                    float_profile([record.overspend_over_ab_floor for record in group]),
                    ", ".join(
                        f"`{key}`={value}"
                        for key, value in Counter(record.t_gap_matches_pullback_gap for record in group).most_common()
                    )
                    or "-",
                ]
            )
            + " |"
        )

    lines.extend(["", "## Reading", ""])
    if standard_groups["arch_hits"]:
        lines.append(
            "Some records have the positive child cone hitting the small-delta "
            "pullback interval.  One-cone separation would need extra legal-window "
            "or phase information."
        )
    else:
        lines.append(
            "No record has the positive child cone hitting the pulled-back "
            "small-delta interval.  This supports the one-cone plus distance "
            "target as a certificate pattern, subject to the hard-band caveat."
        )
    lines.append("")
    lines.append(
        "Caveat: these records still do not populate the theorem hard band; the probe "
        "only tests the shape of the proposed certificate."
    )
    lines.append("")
    lines.append(
        "`Delta/Dm_A` is the denominator-cleared one-cone lattice gap "
        "$\\Delta_t/(D m_A)$ computed at the first positive mismatch. "
        "`gap identity` checks whether it equals the pulled-back critical width "
        "$\\mathcal B_*$."
    )
    lines.append(
        "`parity gap` is the smallest gap available to any odd positive-child "
        "integer below the AB coordinate; `actual/parity` measures how much "
        "extra separation comes from the forced low-entry residue class."
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    """Run the probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--centered-scaled-gate", type=str, default="10")
    args = parser.parse_args()
    paths = tuple(args.csv)
    records = read_records(paths, centered_scaled=Fraction(args.centered_scaled_gate))
    print(summarize(paths, records))


if __name__ == "__main__":
    main()
