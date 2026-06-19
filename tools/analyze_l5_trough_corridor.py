"""Analyze hypothetical L5 trough-corridor candidates from ridge-basin CSVs."""

# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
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
class CorridorRecord:
    """One bad-cell endpoint corridor diagnostic."""

    row: tuple[int, int]
    start: int
    endpoint: str
    bad_width: int
    alpha_source: str
    crossing_arg: int | None
    crossing_side: str
    crossing_distance: int | None
    crossing_equals_s_out: bool
    crossing_branch: int | None
    crossing_ab_height: float | None
    crossing_scale_margin: float | None
    crossing_lower_margin: float | None
    gamma_r: float | None
    gamma_gap: float | None
    gamma_arg: int | None
    gamma_transport_kill: bool
    lambda_arg: int
    lambda_ab_height: float
    lambda_lower_margin: float
    min_post_lower_margin: float | None
    min_post_lower_arg: int | None
    min_out_lower_margin: float
    min_out_lower_arg: int
    s_j_arg: int
    s_out_arg: int
    s_out_contact_height_margin: float
    i_down_first_x: int | None
    i_down_last_x: int | None
    i_down_integer_count: int
    i_down_q_p_hit: bool
    i_down_progression_hits: int
    i_down_first_progression_x: int | None
    q_p_minus_beta: int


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


def side_and_distance(index: int, suffix_start: int, suffix_stop: int) -> tuple[str, int]:
    """Classify an index relative to the suffix."""
    if suffix_start <= index < suffix_stop:
        left = index - suffix_start
        right = suffix_stop - 1 - index
        if left <= right:
            return "J-left", left
        return "J-right", right
    if index < suffix_start:
        return "pre", suffix_start - 1 - index
    return "post", index - suffix_stop


def common(counter: Counter[object], limit: int) -> str:
    """Format common values compactly."""
    if not counter:
        return "-"
    return ", ".join(f"`{key}`:{count}" for key, count in counter.most_common(limit))


def quotient_values_at_entrance(
    record: dict[str, str],
    *,
    entrance: int,
) -> tuple[tuple[Fraction, ...], tuple[Fraction, ...], tuple[Fraction, ...], Fraction]:
    """Return normalized quotient values and AB heights for a candidate entrance."""
    word = parse_word(record["word"])
    length = int(record["length"])
    odd_steps = int(record["odd_steps"])
    suffix_start = int(record["suffix_start"])
    start = int(record["start"])
    q_b = int(record["q_b"])
    profile = cyclic_cocycle_profile(word)
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    shadow = integer_shadow_values(start, word)[:-1]
    multipliers = prefix_multipliers(word)[:-1]
    prefix = multipliers + (profile.linear_part,)
    values: list[Fraction] = []
    heights: list[Fraction] = []
    for index in range(length):
        product_to_entrance = cyclic_segment_multiplier(
            prefix,
            linear_part=profile.linear_part,
            start=index,
            stop=suffix_start,
        )
        q_at_index = Fraction(shadow[index], 1) + Fraction(entrance - q_b, 1) / product_to_entrance
        values.append(q_at_index / ab_floor)
        heights.append((ab_profile.fixed_points[index] - ab_floor) / ab_floor)
    return tuple(values), tuple(heights), prefix, ab_floor


def entrance_thresholds(
    record: dict[str, str],
    *,
    floor_gate: Fraction,
    centered_epsilon: Fraction,
    scale_u: Fraction,
    crossing_arg: int,
) -> tuple[int, int, int, bool, int, int | None]:
    """Return exact integer bounds and progression hits for ``I_r^downarrow``."""
    word = parse_word(record["word"])
    length = int(record["length"])
    odd_steps = int(record["odd_steps"])
    suffix_start = int(record["suffix_start"])
    suffix_stop = int(record["suffix_stop"])
    q_b = int(record["q_b"])
    start = int(record["start"])
    profile = cyclic_cocycle_profile(word)
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    shadow = integer_shadow_values(start, word)[:-1]
    multipliers = prefix_multipliers(word)[:-1]
    prefix = multipliers + (profile.linear_part,)
    heights = tuple((value - ab_floor) / ab_floor for value in ab_profile.fixed_points)

    def m_value(index: int, threshold: Fraction) -> Fraction:
        product_to_entrance = cyclic_segment_multiplier(
            prefix,
            linear_part=profile.linear_part,
            start=index,
            stop=suffix_start,
        )
        return Fraction(q_b, 1) + product_to_entrance * (threshold * ab_floor - Fraction(shadow[index], 1))

    out_indices = tuple(index for index in range(length) if not suffix_start <= index < suffix_stop)
    suffix_indices = range(suffix_start, suffix_stop)
    earlier_out = tuple(index for index in out_indices if suffix_stop <= index < crossing_arg)
    open_terms = [m_value(index, scale_u) for index in suffix_indices]
    open_terms.extend(m_value(index, scale_u) for index in earlier_out)
    open_terms.append(m_value(crossing_arg, scale_u / 2))
    lambda_terms = tuple(m_value(index, floor_gate + heights[index] - centered_epsilon) for index in out_indices)
    lower_open = max(open_terms)
    lower_closed = max(lambda_terms)
    upper = m_value(crossing_arg, scale_u)
    first = max(floor_fraction(lower_open) + 1, ceil_fraction(lower_closed))
    last = floor_fraction(upper)
    count = max(0, last - first + 1)
    q_p = int(record["prefix_base_q_p"])
    q_p_hit = first <= q_p <= last
    progression_hits, first_progression = residue_hits_interval(
        residue=q_p,
        modulus=int(record["suffix_modulus"]),
        first=first,
        last=last,
    )
    return first, last, count, q_p_hit, progression_hits, first_progression


def score_endpoint(
    record: dict[str, str],
    *,
    endpoint: str,
    floor_gate: Fraction,
    centered_scaled_gate: Fraction,
    scale_u: Fraction,
) -> CorridorRecord:
    """Score one bad-cell endpoint."""
    length = int(record["length"])
    suffix_start = int(record["suffix_start"])
    suffix_stop = int(record["suffix_stop"])
    if endpoint == "alpha":
        entrance = int(record["bad_first_x"])
    elif endpoint == "beta":
        entrance = int(record["bad_last_x"])
    else:
        raise ValueError("endpoint must be alpha or beta")
    word = parse_word(record["word"])
    profile = cyclic_cocycle_profile(word)
    values, heights, prefix, _ab_floor = quotient_values_at_entrance(record, entrance=entrance)
    epsilon = centered_scaled_gate / length
    lower_margins = tuple(values[index] - (floor_gate + heights[index] - epsilon) for index in range(length))
    scale_margins = tuple(values[index] - scale_u for index in range(length))
    out_indices = tuple(index for index in range(length) if not suffix_start <= index < suffix_stop)
    post_crossings = [index for index in range(suffix_stop, length) if scale_margins[index] <= 0]
    if post_crossings:
        crossing_arg = post_crossings[0]
        crossing_side, crossing_distance = side_and_distance(
            crossing_arg,
            suffix_start,
            suffix_stop,
        )
        crossing_branch = word[crossing_arg - 1]
    else:
        crossing_arg = None
        crossing_side = "none"
        crossing_distance = None
        crossing_branch = None
    crossing_equals_s_out = crossing_arg == int(record["s_out_u_arg"])
    crossing_ab_height = fraction_to_float(heights[crossing_arg]) if crossing_arg is not None else None
    crossing_scale_margin = fraction_to_float(scale_margins[crossing_arg]) if crossing_arg is not None else None
    crossing_lower_margin = fraction_to_float(lower_margins[crossing_arg]) if crossing_arg is not None else None
    if crossing_arg is not None:
        gamma_terms = []
        for index in out_indices:
            product_from_crossing = cyclic_segment_multiplier(
                prefix,
                linear_part=profile.linear_part,
                start=crossing_arg,
                stop=index,
            )
            gamma_terms.append((index, lower_margins[index] / product_from_crossing))
        gamma_arg, gamma_gap_exact = min(gamma_terms, key=lambda item: item[1])
        gamma_exact = values[crossing_arg] - gamma_gap_exact
        gamma_r = fraction_to_float(gamma_exact)
        gamma_gap = fraction_to_float(gamma_gap_exact)
        gamma_transport_kill = gamma_exact > scale_u
        (
            i_down_first_x,
            i_down_last_x,
            i_down_integer_count,
            i_down_q_p_hit,
            i_down_progression_hits,
            i_down_first_progression_x,
        ) = entrance_thresholds(
            record,
            floor_gate=floor_gate,
            centered_epsilon=epsilon,
            scale_u=scale_u,
            crossing_arg=crossing_arg,
        )
    else:
        gamma_arg = None
        gamma_r = None
        gamma_gap = None
        gamma_transport_kill = False
        i_down_first_x = None
        i_down_last_x = None
        i_down_integer_count = 0
        i_down_q_p_hit = False
        i_down_progression_hits = 0
        i_down_first_progression_x = None
    post_indices = tuple(range(suffix_stop, length))
    if post_indices:
        min_post_lower_arg = min(post_indices, key=lambda index: lower_margins[index])
        min_post_lower_margin = fraction_to_float(lower_margins[min_post_lower_arg])
    else:
        min_post_lower_arg = None
        min_post_lower_margin = None
    min_out_lower_arg = min(out_indices, key=lambda index: lower_margins[index])
    lambda_arg = int(record["lambda_out_arg"])
    return CorridorRecord(
        row=(length, int(record["odd_steps"])),
        start=int(record["start"]),
        endpoint=endpoint,
        bad_width=int(record["bad_integer_count"]),
        alpha_source=record.get("bad_alpha_source", ""),
        crossing_arg=crossing_arg,
        crossing_side=crossing_side,
        crossing_distance=crossing_distance,
        crossing_equals_s_out=crossing_equals_s_out,
        crossing_branch=crossing_branch,
        crossing_ab_height=crossing_ab_height,
        crossing_scale_margin=crossing_scale_margin,
        crossing_lower_margin=crossing_lower_margin,
        gamma_r=gamma_r,
        gamma_gap=gamma_gap,
        gamma_arg=gamma_arg,
        gamma_transport_kill=gamma_transport_kill,
        lambda_arg=lambda_arg,
        lambda_ab_height=fraction_to_float(heights[lambda_arg]),
        lambda_lower_margin=fraction_to_float(lower_margins[lambda_arg]),
        min_post_lower_margin=min_post_lower_margin,
        min_post_lower_arg=min_post_lower_arg,
        min_out_lower_margin=fraction_to_float(lower_margins[min_out_lower_arg]),
        min_out_lower_arg=min_out_lower_arg,
        s_j_arg=int(record["s_j_u_arg"]),
        s_out_arg=int(record["s_out_u_arg"]),
        s_out_contact_height_margin=float(record["s_out_contact_height_margin"]),
        i_down_first_x=i_down_first_x,
        i_down_last_x=i_down_last_x,
        i_down_integer_count=i_down_integer_count,
        i_down_q_p_hit=i_down_q_p_hit,
        i_down_progression_hits=i_down_progression_hits,
        i_down_first_progression_x=i_down_first_progression_x,
        q_p_minus_beta=int(record["q_p_minus_bad_last_x"]),
    )


def summarize(path: Path, *, top: int, floor_gate: Fraction, centered_scaled_gate: Fraction, scale_u: Fraction) -> None:
    """Print a Markdown summary for a scored L5 CSV."""
    with path.open() as handle:
        source = [row for row in csv.DictReader(handle) if int(row["bad_integer_count"]) > 0]
    scored = [
        score_endpoint(
            row,
            endpoint=endpoint,
            floor_gate=floor_gate,
            centered_scaled_gate=centered_scaled_gate,
            scale_u=scale_u,
        )
        for row in source
        for endpoint in ("alpha", "beta")
    ]
    beta = [item for item in scored if item.endpoint == "beta"]
    crossing_distances = [item.crossing_distance for item in beta if item.crossing_distance is not None]
    crossing_scale = [item.crossing_scale_margin for item in beta if item.crossing_scale_margin is not None]
    crossing_lower = [item.crossing_lower_margin for item in beta if item.crossing_lower_margin is not None]
    crossing_heights = [item.crossing_ab_height for item in beta if item.crossing_ab_height is not None]
    gamma_values = [item.gamma_r for item in beta if item.gamma_r is not None]
    gamma_gaps = [item.gamma_gap for item in beta if item.gamma_gap is not None]
    lambda_heights = [item.lambda_ab_height for item in beta]
    lambda_lower = [item.lambda_lower_margin for item in beta]
    post_lower = [item.min_post_lower_margin for item in beta if item.min_post_lower_margin is not None]
    min_out_lower = [item.min_out_lower_margin for item in beta]
    i_down_counts = [item.i_down_integer_count for item in beta if item.crossing_arg is not None]
    print(f"## `{path}`")
    print()
    print(f"- bad intervals: `{len(source)}`")
    print(f"- endpoint samples: `{len(scored)}`")
    print(f"- beta post-downcrossings: `{sum(item.crossing_arg is not None for item in beta)}`")
    print(f"- beta crossing branches: {common(Counter(item.crossing_branch for item in beta), top)}")
    print(f"- beta crossing sides: {common(Counter(item.crossing_side for item in beta), top)}")
    print(f"- beta crossing equals `S_out`: `{sum(item.crossing_equals_s_out for item in beta)}`")
    print(f"- beta crossing distance min/q50/top: `{profile_int(crossing_distances)}`")
    print(f"- beta crossing AB height min/q50/top: `{profile_float(crossing_heights)}`")
    print(f"- beta Gamma_r min/q50/top: `{profile_float(gamma_values)}`")
    print(f"- beta q_r-Gamma_r min/q50/top: `{profile_float(gamma_gaps)}`")
    print(f"- beta Gamma transport kills: `{sum(item.gamma_transport_kill for item in beta)}`")
    print(f"- beta Gamma args: {common(Counter(item.gamma_arg for item in beta), top)}")
    print(f"- beta Lambda AB height min/q50/top: `{profile_float(lambda_heights)}`")
    print(f"- beta crossing scale margin min/q50/top: `{profile_float(crossing_scale)}`")
    print(f"- beta crossing lower margin min/q50/top: `{profile_float(crossing_lower)}`")
    print(f"- beta lambda lower margin min/q50/top: `{profile_float(lambda_lower)}`")
    print(f"- beta min post lower margin min/q50/top: `{profile_float(post_lower)}`")
    print(f"- beta min outside lower margin min/q50/top: `{profile_float(min_out_lower)}`")
    print(f"- alpha source: {common(Counter(item.alpha_source for item in beta), top)}")
    print(
        f"- S_out contact height margin min/q50/top: "
        f"`{profile_float([item.s_out_contact_height_margin for item in beta])}`"
    )
    print(f"- I_down integer count min/q50/top: `{profile_int(i_down_counts)}`")
    print(f"- I_down Q_p hits: `{sum(item.i_down_q_p_hit for item in beta)}`")
    print(f"- I_down progression hits: `{sum(item.i_down_progression_hits for item in beta)}`")
    print(
        f"- common I_down first progression x: "
        f"{common(Counter(item.i_down_first_progression_x for item in beta if item.i_down_first_progression_x), top)}"
    )
    print(f"- Q_p-beta min/q50/top: `{profile_int([item.q_p_minus_beta for item in beta])}`")
    print(
        f"- common beta quads `(S_J,cross,S_out,Lambda)`: "
        f"{common(Counter((item.s_j_arg, item.crossing_arg, item.s_out_arg, item.lambda_arg) for item in beta), top)}"
    )
    print()


def main() -> None:
    """Run the trough-corridor analyzer."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--floor-gate", type=str, default="0.15")
    parser.add_argument("--centered-scaled-gate", type=str, default="10")
    parser.add_argument("--scale-u", type=str, default="1")
    parser.add_argument("--top", type=int, default=8)
    args = parser.parse_args()

    floor_gate = Fraction(args.floor_gate)
    centered_scaled_gate = Fraction(args.centered_scaled_gate)
    scale_u = Fraction(args.scale_u)
    print("# L5 Trough-Corridor Diagnostics")
    print()
    for path in args.csv:
        summarize(
            path,
            top=args.top,
            floor_gate=floor_gate,
            centered_scaled_gate=centered_scaled_gate,
            scale_u=scale_u,
        )


if __name__ == "__main__":
    main()
