"""Targeted ABC Layer 2 P1 endpoint-spectrum extractor."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import sys
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_ab_sturmian_layer import (
    DEFAULT_CENTERED_GATE,
    DEFAULT_FLOOR_GATE,
    active_window_type,
    build_transport_table_to_entrance,
    source_family,
)
from tools.probe_abc_layer1_falsification import active_cell_intervals_for_candidates
from tools.probe_abc_layer15_p5_normalized_interface import branch_label, local_word_for_support_index
from tools.probe_floor_phase_selector import ab_support_positions

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/abc_layer2_p1_endpoint_spectrum_20260702"
DEFAULT_CASES = (
    "149:94:84:53,"
    "485:306:84:53,"
    "1539:971:1054:665,"
    "4701:2966:1054:665,"
    "1997:1259:84:53,"
    "3929:2477:84:53,"
    "7205:4545:84:53"
)


@dataclass(frozen=True)
class CaseSpec:
    n: int
    u: int
    parent_p: int
    parent_j: int


@dataclass(frozen=True)
class RowStatic:
    word: tuple[int, ...]
    profile: object
    floor_coordinate: Fraction
    fixed_points: tuple[Fraction, ...]
    support_positions: tuple[int, ...]


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def ceil_div(num: int, den: int) -> int:
    if den <= 0:
        raise ValueError("denominator must be positive")
    return -((-num) // den)


def parse_cases_spec(spec: str) -> tuple[CaseSpec, ...]:
    cases: list[CaseSpec] = []
    for chunk in spec.split(","):
        item = chunk.strip()
        if not item:
            continue
        n_text, u_text, p_text, j_text = item.split(":")
        cases.append(
            CaseSpec(
                n=int(n_text),
                u=int(u_text),
                parent_p=int(p_text),
                parent_j=int(j_text),
            )
        )
    if not cases:
        raise ValueError("expected at least one case")
    return tuple(cases)


def parse_h_values(spec: str) -> tuple[int, ...] | None:
    item = spec.strip()
    if not item:
        return None
    values: list[int] = []
    for chunk in item.split(","):
        entry = chunk.strip()
        if entry:
            values.append(int(entry))
    return tuple(dict.fromkeys(values)) or None


def parse_row_filter(spec: str) -> set[tuple[int, int]] | None:
    item = spec.strip()
    if not item:
        return None
    rows: set[tuple[int, int]] = set()
    for chunk in item.split(","):
        entry = chunk.strip()
        if not entry:
            continue
        n_text, u_text = entry.split(":")
        rows.add((int(n_text), int(u_text)))
    return rows or None


def winning_phase_from_source(source: str | None, *, family_hint: str) -> tuple[int, ...]:
    if not source:
        return ()
    phases: list[int] = []
    for token in source.split(";"):
        bits = token.split(":")
        if len(bits) < 3:
            continue
        if bits[0] != family_hint:
            continue
        if not bits[2].startswith("t"):
            continue
        phases.append(int(bits[2][1:]))
    return tuple(dict.fromkeys(phases))


def affine_phase_bound(*, slope_num: int, intercept_num: int) -> tuple[str, int] | None:
    if slope_num == 0:
        return None if intercept_num >= 0 else None
    if slope_num > 0:
        return ("lower", ceil_div(-intercept_num, slope_num))
    return ("upper", (-intercept_num) // slope_num)


@lru_cache(maxsize=None)
def build_row_static(n: int, u: int) -> RowStatic:
    word = uniform_ab_parity_vector(n, u)
    profile = cyclic_cocycle_profile(word)
    floor_coordinate = profile.floor_coordinate
    fixed_points = tuple(profile.fixed_points)
    support_positions = tuple(ab_support_positions(n, u))
    return RowStatic(
        word=word,
        profile=profile,
        floor_coordinate=floor_coordinate,
        fixed_points=fixed_points,
        support_positions=support_positions,
    )


def phase_competition_record(
    *,
    t: int,
    p_index: int,
    p_entry: object,
    t_entry: object,
    alpha_p: int,
    beta_p: int,
    threshold_num: int,
    threshold_den: int,
    winning_lower_phases: tuple[int, ...],
    winning_upper_source: str,
    profile: object,
    epsilon: Fraction,
) -> dict[str, object]:
    del profile  # kept in signature for future extension / clarity
    del epsilon
    slope_num = t_entry.pow2_ell * p_entry.pow3_odd - p_entry.pow2_ell * t_entry.pow3_odd
    intercept_num = -t_entry.offset * p_entry.pow3_odd + p_entry.offset * t_entry.pow3_odd

    order_bound = affine_phase_bound(slope_num=slope_num, intercept_num=intercept_num)
    center_slope_num = slope_num * threshold_den
    center_intercept_num = intercept_num * threshold_den - (t_entry.pow3_odd * p_entry.pow3_odd) * threshold_num
    center_bound = affine_phase_bound(slope_num=center_slope_num, intercept_num=center_intercept_num)

    lower_candidates = [
        bound for bound in (order_bound, center_bound) if bound is not None and bound[0] == "lower"
    ]
    upper_candidates = [
        bound for bound in (order_bound, center_bound) if bound is not None and bound[0] == "upper"
    ]

    phase_lower_bound = max((bound[1] for bound in lower_candidates), default=None)
    phase_upper_bound = min((bound[1] for bound in upper_candidates), default=None)

    lower_gap = "" if phase_lower_bound is None else alpha_p - phase_lower_bound
    upper_gap = "" if phase_upper_bound is None else phase_upper_bound - beta_p

    lower_roles = sorted(bound[0] for bound in lower_candidates if bound[1] == phase_lower_bound)
    upper_roles = sorted(bound[0] for bound in upper_candidates if bound[1] == phase_upper_bound)

    is_lower_winner = int(t in winning_lower_phases)
    is_upper_winner = int(f"t{t}" in winning_upper_source)

    return {
        "phase_p": p_index,
        "comparison_t": t,
        "A_pt": slope_num,
        "B_pt": intercept_num,
        "order_bound_kind": "" if order_bound is None else order_bound[0],
        "order_bound_value": "" if order_bound is None else order_bound[1],
        "center_bound_kind": "" if center_bound is None else center_bound[0],
        "center_bound_value": "" if center_bound is None else center_bound[1],
        "phase_lower_bound": "" if phase_lower_bound is None else phase_lower_bound,
        "phase_upper_bound": "" if phase_upper_bound is None else phase_upper_bound,
        "lower_gap_to_winner": lower_gap,
        "upper_gap_to_winner": upper_gap,
        "phase_lower_role": "" if not lower_roles else ",".join(lower_roles),
        "phase_upper_role": "" if not upper_roles else ",".join(upper_roles),
        "is_lower_winner_t": is_lower_winner,
        "is_upper_winner_t": is_upper_winner,
    }


def build_case_rows(
    *,
    case: CaseSpec,
    h_values: tuple[int, ...],
    gap_threshold: int,
    include_competition_rows: bool = True,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    row_static = build_row_static(case.n, case.u)
    word = row_static.word
    profile = row_static.profile
    floor_coordinate = row_static.floor_coordinate
    fixed_points = row_static.fixed_points
    phase = case.parent_p + 2
    epsilon = DEFAULT_CENTERED_GATE / case.n
    threshold_pairs: tuple[tuple[int, int], ...] = ()
    if include_competition_rows:
        threshold_pairs = tuple(
            (
                threshold.numerator,
                threshold.denominator,
            )
            for threshold in ((ab_value - floor_coordinate) - epsilon * floor_coordinate for ab_value in fixed_points)
        )

    detail_rows: list[dict[str, object]] = []
    summary_rows: list[dict[str, object]] = []

    determinant_defect = case.parent_j * case.n - case.parent_p * case.u
    margin_m = 8 * case.u - 5 * case.n
    row_branch = branch_label(defect=determinant_defect, margin=margin_m, parent_j=case.parent_j, u=case.u)

    support_positions = row_static.support_positions
    support_point = phase - 1
    support_adjacent = support_point in support_positions
    support_index = ""
    wall_delta = ""
    local_word = ""
    wall_class = "outside"
    if support_adjacent:
        support_index_int = support_positions.index(support_point)
        q_j = support_positions[support_index_int]
        d_j = support_index_int * case.n - q_j * case.u
        wall_delta_int = d_j - (case.n - case.u)
        support_index = support_index_int
        wall_delta = wall_delta_int
        local_word = local_word_for_support_index(case.n, case.u, support_index=support_index_int)
        if 3 * case.u - 2 * case.n <= wall_delta_int < 0:
            wall_class = "left-neighbor"
        elif 0 <= wall_delta_int < margin_m:
            wall_class = "active-main"
        elif margin_m <= wall_delta_int < 5 * case.u - 3 * case.n:
            wall_class = "right-neighbor"

    for h in h_values:
        entrance = (phase + h) % case.n
        intervals = active_cell_intervals_for_candidates(
            word,
            entrance=entrance,
            ab_values=fixed_points,
            ab_floor=floor_coordinate,
            floor_gate=DEFAULT_FLOOR_GATE,
            epsilon=epsilon,
            candidates=(phase,),
        )
        if not intervals:
            continue
        if len(intervals) != 1:
            raise ValueError(f"expected exactly one interval for row ({case.n},{case.u}) h={h}, got {len(intervals)}")

        interval = intervals[0]
        transports = build_transport_table_to_entrance(word, entrance=entrance)
        p_entry = transports[phase]
        alpha_p = int(interval["first"])
        beta_p = int(interval["last"])
        lower_source = str(interval["lower_source"]) if interval["lower_source"] is not None else ""
        upper_source = str(interval["upper_source"]) if interval["upper_source"] is not None else ""
        winning_lower_type = source_family(lower_source or None)
        winning_upper_type = source_family(upper_source or None)
        winning_lower_phases = ()
        if "center" in winning_lower_type:
            winning_lower_phases = winning_phase_from_source(lower_source, family_hint="center")
        elif "order" in winning_lower_type:
            winning_lower_phases = winning_phase_from_source(lower_source, family_hint="order")

        kept_rows = 0
        near_lower_count = 0
        near_upper_count = 0
        if include_competition_rows:
            for t, t_entry in enumerate(transports):
                competition = phase_competition_record(
                    t=t,
                    p_index=phase,
                    p_entry=p_entry,
                    t_entry=t_entry,
                    alpha_p=alpha_p,
                    beta_p=beta_p,
                    threshold_num=threshold_pairs[t][0],
                    threshold_den=threshold_pairs[t][1],
                    winning_lower_phases=winning_lower_phases,
                    winning_upper_source=upper_source,
                    profile=profile,
                    epsilon=epsilon,
                )
                lower_gap = competition["lower_gap_to_winner"]
                upper_gap = competition["upper_gap_to_winner"]
                is_near_lower = isinstance(lower_gap, int) and lower_gap <= gap_threshold
                is_near_upper = isinstance(upper_gap, int) and upper_gap <= gap_threshold
                competition["is_near_lower_t"] = int(is_near_lower)
                competition["is_near_upper_t"] = int(is_near_upper)
                if is_near_lower and is_near_upper:
                    competition["near_t_source_class"] = "both"
                elif is_near_lower:
                    competition["near_t_source_class"] = f"lower:{competition['phase_lower_role'] or 'unknown'}"
                elif is_near_upper:
                    competition["near_t_source_class"] = f"upper:{competition['phase_upper_role'] or 'unknown'}"
                else:
                    competition["near_t_source_class"] = ""
                near_lower_count += int(is_near_lower)
                near_upper_count += int(is_near_upper)
                if not (
                    competition["is_lower_winner_t"]
                    or competition["is_upper_winner_t"]
                    or is_near_lower
                    or is_near_upper
                ):
                    continue
                kept_rows += 1
                detail_rows.append(
                    {
                        "n": case.n,
                        "u": case.u,
                        "parent_P": case.parent_p,
                        "parent_J": case.parent_j,
                        "determinant_defect": determinant_defect,
                        "branch_label": row_branch,
                        "phase_p": phase,
                        "entrance_b": entrance,
                        "h": h,
                        "window_type": active_window_type(
                            width=beta_p - alpha_p + 1,
                            lower_source=lower_source or None,
                            upper_source=upper_source or None,
                        ),
                        "winning_lower_type": winning_lower_type,
                        "winning_upper_type": winning_upper_type,
                        "alpha_p": alpha_p,
                        "beta_p": beta_p,
                        "support_adjacent_flag": int(support_adjacent),
                        "support_index_j": support_index,
                        "wall_delta": wall_delta,
                        "wall_class": wall_class,
                        "local_word": local_word,
                        "lower_source": lower_source,
                        "upper_source": upper_source,
                        **competition,
                    }
                )

        summary_rows.append(
            {
                "n": case.n,
                "u": case.u,
                "parent_P": case.parent_p,
                "parent_J": case.parent_j,
                "determinant_defect": determinant_defect,
                "branch_label": row_branch,
                "phase_p": phase,
                "entrance_b": entrance,
                "h": h,
                "support_adjacent_flag": int(support_adjacent),
                "wall_class": wall_class,
                "local_word": local_word,
                "winning_lower_type": winning_lower_type,
                "winning_lower_phase_t_values": "" if not winning_lower_phases else jsonish(winning_lower_phases),
                "winning_upper_type": winning_upper_type,
                "alpha_p": alpha_p,
                "beta_p": beta_p,
                "near_lower_count": near_lower_count,
                "near_upper_count": near_upper_count,
                "kept_phase_rows": kept_rows,
                "competition_rows_emitted": int(include_competition_rows),
            }
        )

    return detail_rows, summary_rows


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--max-h", type=int, default=12)
    parser.add_argument("--h-values", default="")
    parser.add_argument("--gap-threshold", type=int, default=4)
    parser.add_argument("--include-rows", default="")
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    cases = parse_cases_spec(args.cases)
    include_rows = parse_row_filter(args.include_rows)
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(0, args.max_h + 1))

    detail_rows: list[dict[str, object]] = []
    summary_rows: list[dict[str, object]] = []
    filtered_cases = [
        case
        for case in cases
        if include_rows is None or (case.n, case.u) in include_rows
    ]
    for index, case in enumerate(filtered_cases, start=1):
        print(
            f"[p1-case-start] {index}/{len(filtered_cases)} n={case.n} u={case.u} "
            f"h_count={len(h_values)}",
            file=sys.stderr,
            flush=True,
        )
        case_detail_rows, case_summary_rows = build_case_rows(
            case=case,
            h_values=h_values,
            gap_threshold=args.gap_threshold,
        )
        detail_rows.extend(case_detail_rows)
        summary_rows.extend(case_summary_rows)
        print(
            f"[p1-case-done] n={case.n} u={case.u} kept_phase_rows={len(case_detail_rows)} "
            f"cell_rows={len(case_summary_rows)}",
            file=sys.stderr,
            flush=True,
        )

    detail_rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"]), int(row["comparison_t"])))
    summary_rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"])))

    detail_path = args.output_prefix.parent / f"{args.output_prefix.name}_detail.csv"
    summary_path = args.output_prefix.parent / f"{args.output_prefix.name}_cells.csv"
    append_csv_rows(detail_path, detail_rows)
    append_csv_rows(summary_path, summary_rows)

    print(f"detail_written={detail_path}")
    print(f"cells_written={summary_path}")
    print(f"case_count={len(filtered_cases)}")
    print(f"detail_row_count={len(detail_rows)}")
    print(f"cell_row_count={len(summary_rows)}")


if __name__ == "__main__":
    main()
