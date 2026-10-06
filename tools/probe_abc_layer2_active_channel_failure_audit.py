"""Targeted ABC Layer 2 active-channel failure audit."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import sys
from fractions import Fraction
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_ab_sturmian_layer import (
    DEFAULT_CENTERED_GATE,
    DEFAULT_FLOOR_GATE,
    apply_integer_affine_bound_with_source,
    build_transport_table_to_entrance,
    harmful_middle_shape,
    selector_metrics,
    source_family,
)
from tools.probe_abc_layer15_p5_normalized_interface import local_word_for_support_index
from tools.probe_abc_layer2_p1_endpoint_spectrum import (
    CaseSpec,
    build_row_static,
    parse_cases_spec,
    parse_h_values,
    parse_row_filter,
    winning_phase_from_source,
)
from tools.probe_abc_layer2_p2_slack_difference import (
    cocycle_state_text,
    defect_delta_parameter,
    fraction_text,
)

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/abc_layer2_active_channel_failure_audit_20260703"
DEFAULT_CASES = (
    "485:306:84:53,"
    "1997:1259:84:53,"
    "3929:2477:84:53,"
    "7205:4545:84:53"
)


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def source_origin(source: str) -> str:
    if not source:
        return ""
    head = source.split(";", 1)[0]
    return head.split(":", 1)[0]


def phase_thresholds(ab_values: tuple[Fraction, ...], *, ab_floor: Fraction, epsilon: Fraction) -> tuple[tuple[int, int], ...]:
    return tuple(
        (
            threshold.numerator,
            threshold.denominator,
        )
        for threshold in ((ab_value - ab_floor) - epsilon * ab_floor for ab_value in ab_values)
    )


def build_entrance_context(
    *,
    word: tuple[int, ...],
    entrance: int,
    floor_coordinate: Fraction,
    threshold_pairs: tuple[tuple[int, int], ...],
) -> dict[str, object]:
    floor_const = DEFAULT_FLOOR_GATE * floor_coordinate
    return {
        "transports": build_transport_table_to_entrance(word, entrance=entrance),
        "threshold_pairs": threshold_pairs,
        "floor_const_num": floor_const.numerator,
        "floor_const_den": floor_const.denominator,
        "ab_floor_num": floor_coordinate.numerator,
        "ab_floor_den": floor_coordinate.denominator,
    }


def candidate_interval_audit(
    *,
    phase_p: int,
    comparison_t: int,
    entrance_context: dict[str, object],
) -> dict[str, object]:
    transports = entrance_context["transports"]
    p_entry = transports[phase_p]
    t_entry = transports[comparison_t]
    lower: int | None = None
    upper: int | None = None
    lower_source: str | None = None
    upper_source: str | None = None
    valid = True

    floor_const_num = int(entrance_context["floor_const_num"])
    floor_const_den = int(entrance_context["floor_const_den"])
    ab_floor_num = int(entrance_context["ab_floor_num"])
    ab_floor_den = int(entrance_context["ab_floor_den"])
    threshold_pairs = entrance_context["threshold_pairs"]

    lower, upper, lower_source, upper_source, valid = apply_integer_affine_bound_with_source(
        lower=lower,
        upper=upper,
        lower_source=lower_source,
        upper_source=upper_source,
        slope_num=p_entry.pow2_ell * floor_const_den,
        intercept_num=-(p_entry.offset * floor_const_den + p_entry.pow3_odd * floor_const_num),
        source=f"floor:p{phase_p}",
    )
    if valid:
        lower, upper, lower_source, upper_source, valid = apply_integer_affine_bound_with_source(
            lower=lower,
            upper=upper,
            lower_source=lower_source,
            upper_source=upper_source,
            slope_num=-(p_entry.pow2_ell * ab_floor_den),
            intercept_num=p_entry.pow3_odd * ab_floor_num + p_entry.offset * ab_floor_den,
            source=f"cap:p{phase_p}",
        )

    for index, other_entry in enumerate(transports):
        if not valid:
            break
        slope_num = other_entry.pow2_ell * p_entry.pow3_odd - p_entry.pow2_ell * other_entry.pow3_odd
        intercept_num = -other_entry.offset * p_entry.pow3_odd + p_entry.offset * other_entry.pow3_odd
        lower, upper, lower_source, upper_source, valid = apply_integer_affine_bound_with_source(
            lower=lower,
            upper=upper,
            lower_source=lower_source,
            upper_source=upper_source,
            slope_num=slope_num,
            intercept_num=intercept_num,
            source=f"order:p{phase_p}:t{index}",
        )
        if not valid:
            break
        threshold_num, threshold_den = threshold_pairs[index]
        lower, upper, lower_source, upper_source, valid = apply_integer_affine_bound_with_source(
            lower=lower,
            upper=upper,
            lower_source=lower_source,
            upper_source=upper_source,
            slope_num=slope_num * threshold_den,
            intercept_num=intercept_num * threshold_den - (other_entry.pow3_odd * p_entry.pow3_odd) * threshold_num,
            source=f"center:p{phase_p}:t{index}",
        )

    interval_valid = valid and lower is not None and upper is not None and lower <= upper
    alpha = "" if lower is None else lower
    beta = "" if upper is None else upper
    lower_type = source_family(lower_source)
    upper_type = source_family(upper_source)
    lower_winner_t_values: tuple[int, ...] = ()
    if "center" in lower_type:
        lower_winner_t_values = winning_phase_from_source(lower_source, family_hint="center")
    elif "order" in lower_type:
        lower_winner_t_values = winning_phase_from_source(lower_source, family_hint="order")

    phi_z = ""
    phi_z_sign = ""
    selector_gap = ""
    residue_state = ""
    cocycle_state = cocycle_state_text(
        ell_p=p_entry.ell,
        odd_p=p_entry.odd,
        offset_p=p_entry.offset,
        ell_t=t_entry.ell,
        odd_t=t_entry.odd,
        offset_t=t_entry.offset,
    )
    if interval_valid:
        threshold_num, threshold_den = threshold_pairs[comparison_t]
        a_pt = t_entry.pow2_ell * p_entry.pow3_odd - p_entry.pow2_ell * t_entry.pow3_odd
        b_pt = -t_entry.offset * p_entry.pow3_odd + p_entry.offset * t_entry.pow3_odd
        phi_z_value = Fraction(
            a_pt * int(beta) * threshold_den + b_pt * threshold_den - (t_entry.pow3_odd * p_entry.pow3_odd) * threshold_num,
            threshold_den,
        )
        phi_z = fraction_text(phi_z_value)
        phi_z_sign = "nonnegative" if phi_z_value >= 0 else "negative"
        shape = harmful_middle_shape(
            interval_first=int(alpha),
            interval_last=int(beta),
            ell=p_entry.ell,
            odd=p_entry.odd,
            offset=p_entry.offset,
        )
        selector = selector_metrics(
            interval_first=int(alpha),
            interval_last=int(beta),
            q_residue=int(shape["q_residue"]),
            q_modulus=int(shape["q_modulus"]),
        )
        selector_gap = int(selector["selector_gap"])
        residue_state = (
            f"q:{shape['q_residue']}/{shape['q_modulus']};"
            f"t:{shape['t_residue']}/{shape['t_modulus']}"
        )

    return {
        "interval_valid": int(interval_valid),
        "alpha": alpha,
        "beta": beta,
        "alpha_minus_beta": "" if lower is None or upper is None else lower - upper,
        "lower_source": "" if lower_source is None else lower_source,
        "upper_source": "" if upper_source is None else upper_source,
        "lower_source_origin": source_origin("" if lower_source is None else lower_source),
        "upper_source_origin": source_origin("" if upper_source is None else upper_source),
        "lower_winner_type": lower_type,
        "upper_winner_type": upper_type,
        "lower_winner_t_values": lower_winner_t_values,
        "phi_z": phi_z,
        "phi_z_sign": phi_z_sign,
        "selector_gap": selector_gap,
        "residue_state": residue_state,
        "cocycle_state": cocycle_state,
    }


def nearest_support_relation(*, n: int, u: int, phase_p: int) -> dict[str, object]:
    row_static = build_row_static(n, u)
    support_positions = row_static.support_positions
    target_q = phase_p - 1
    nearest_index = min(
        range(len(support_positions)),
        key=lambda index: (abs(target_q - support_positions[index]), index),
    )
    nearest_q = support_positions[nearest_index]
    wall_delta = nearest_index * n - nearest_q * u - (n - u)
    margin_m = 8 * u - 5 * n
    wall_class = "outside"
    if 3 * u - 2 * n <= wall_delta < 0:
        wall_class = "left-neighbor"
    elif 0 <= wall_delta < margin_m:
        wall_class = "active-main"
    elif margin_m <= wall_delta < 5 * u - 3 * n:
        wall_class = "right-neighbor"
    return {
        "nearest_support_q": nearest_q,
        "nearest_support_j": nearest_index,
        "support_translation": target_q - nearest_q,
        "wall_delta": wall_delta,
        "wall_class": wall_class,
        "local_word": local_word_for_support_index(n, u, support_index=nearest_index),
    }


def find_nearby_anchor_hits(
    *,
    n: int,
    parent_p: int,
    eta_radius: int,
    theta_radius: int,
    entrance_context: dict[str, object],
) -> tuple[str, ...]:
    hits: list[str] = []
    base_phase = parent_p + 2
    base_t = 2
    for eta in range(-eta_radius, eta_radius + 1):
        phase_p = (base_phase + eta) % n
        if phase_p == base_phase:
            continue
        interval = candidate_interval_audit(
            phase_p=phase_p,
            comparison_t=base_t,
            entrance_context=entrance_context,
        )
        if int(interval["interval_valid"]) != 1:
            continue
        for theta in range(-theta_radius, theta_radius + 1):
            comparison_t = (base_t + theta) % n
            if comparison_t in interval["lower_winner_t_values"]:
                hits.append(f"eta={eta}:theta={theta}:p={phase_p}:t={comparison_t}")
    return tuple(dict.fromkeys(hits))


def choose_failure_class(*, flags: list[str]) -> str:
    priority = (
        "nearby_anchor_appears",
        "active_h_range_missed",
        "alpha_gt_beta",
        "lower_endpoint_winner_changed",
        "upper_endpoint_winner_changed",
        "phi_z_below_threshold",
        "support_adjacency_translated",
        "support_adjacency_lost",
        "parent_anchor_survives",
    )
    for item in priority:
        if item in flags:
            return item
    return "unclassified"


def choose_immediate_gate_cause(
    *,
    interval_valid: int,
    lower_winner_type: str,
    upper_winner_type: str,
    phi_z_sign: str,
    support_translation: int,
    eta_radius: int,
) -> str:
    if interval_valid != 1:
        return "alpha_gt_beta"
    if lower_winner_type != "center":
        return "lower_endpoint_winner_changed"
    if upper_winner_type != "cap":
        return "upper_endpoint_winner_changed"
    if phi_z_sign == "negative":
        return "phi_z_below_threshold"
    if support_translation == 0:
        return "parent_anchor_survives"
    if abs(support_translation) <= eta_radius:
        return "support_adjacency_translated"
    return "support_adjacency_lost"


def build_rows(
    *,
    cases_spec: str,
    h_values: tuple[int, ...],
    include_rows: set[tuple[int, int]] | None,
    eta_radius: int,
    theta_radius: int,
    progress: bool = False,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    cases = parse_cases_spec(cases_spec)
    filtered_cases = tuple(
        case
        for case in cases
        if include_rows is None or (case.n, case.u) in include_rows
    )
    baseline_by_parent: dict[tuple[int, int], CaseSpec] = {}
    for case in filtered_cases:
        defect = case.parent_j * case.n - case.parent_p * case.u
        if defect != 1:
            continue
        key = (case.parent_p, case.parent_j)
        current = baseline_by_parent.get(key)
        if current is None or case.n > current.n:
            baseline_by_parent[key] = case

    detail_rows: list[dict[str, object]] = []
    baseline_active_h: dict[tuple[int, int], set[int]] = {}
    row_active_h: dict[tuple[int, int], set[int]] = {}
    row_nearby_hits: dict[tuple[int, int], set[str]] = {}

    for case_index, case in enumerate(filtered_cases, start=1):
        if progress:
            print(
                f"[fail-audit-case-start] {case_index}/{len(filtered_cases)} "
                f"n={case.n} u={case.u} h_count={len(h_values)} eta_radius={eta_radius} theta_radius={theta_radius}",
                file=sys.stderr,
                flush=True,
            )
        row_static = build_row_static(case.n, case.u)
        word = row_static.word
        floor_coordinate = row_static.floor_coordinate
        epsilon = DEFAULT_CENTERED_GATE / case.n
        threshold_pairs = phase_thresholds(row_static.fixed_points, ab_floor=floor_coordinate, epsilon=epsilon)
        phase_p = case.parent_p + 2
        comparison_t = 2
        defect = case.parent_j * case.n - case.parent_p * case.u
        delta_param = defect_delta_parameter(defect=defect, parent_p=case.parent_p)
        relation = nearest_support_relation(n=case.n, u=case.u, phase_p=phase_p)
        baseline_case = baseline_by_parent.get((case.parent_p, case.parent_j))
        baseline_row_label = "" if baseline_case is None else f"{baseline_case.n}:{baseline_case.u}"

        for h_index, h in enumerate(h_values, start=1):
            entrance = (phase_p + h) % case.n
            entrance_context = build_entrance_context(
                word=word,
                entrance=entrance,
                floor_coordinate=floor_coordinate,
                threshold_pairs=threshold_pairs,
            )
            audit = candidate_interval_audit(
                phase_p=phase_p,
                comparison_t=comparison_t,
                entrance_context=entrance_context,
            )
            nearby_hits = find_nearby_anchor_hits(
                n=case.n,
                parent_p=case.parent_p,
                eta_radius=eta_radius,
                theta_radius=theta_radius,
                entrance_context=entrance_context,
            )
            row_nearby_hits.setdefault((case.n, case.u), set()).update(nearby_hits)
            if int(audit["interval_valid"]) == 1:
                row_active_h.setdefault((case.n, case.u), set()).add(h)
                if defect == 1:
                    baseline_active_h.setdefault((case.parent_p, case.parent_j), set()).add(h)

            flags: list[str] = []
            if int(audit["interval_valid"]) != 1:
                alpha_value = audit["alpha"]
                beta_value = audit["beta"]
                if alpha_value != "" and beta_value != "" and int(alpha_value) > int(beta_value):
                    flags.append("alpha_gt_beta")
            else:
                if comparison_t not in audit["lower_winner_t_values"]:
                    flags.append("lower_endpoint_winner_changed")
                if str(audit["upper_winner_type"]) != "cap":
                    flags.append("upper_endpoint_winner_changed")
                if str(audit["phi_z_sign"]) == "negative":
                    flags.append("phi_z_below_threshold")
                support_translation = int(relation["support_translation"])
                if support_translation == 0:
                    pass
                elif abs(support_translation) <= eta_radius:
                    flags.append("support_adjacency_translated")
                else:
                    flags.append("support_adjacency_lost")

            if defect != 1 and h in baseline_active_h.get((case.parent_p, case.parent_j), set()) and int(audit["interval_valid"]) != 1:
                flags.append("active_h_range_missed")
            if nearby_hits:
                flags.append("nearby_anchor_appears")
            if not flags and int(audit["interval_valid"]) == 1:
                flags.append("parent_anchor_survives")

            immediate_gate_cause = choose_immediate_gate_cause(
                interval_valid=int(audit["interval_valid"]),
                lower_winner_type=str(audit["lower_winner_type"]),
                upper_winner_type=str(audit["upper_winner_type"]),
                phi_z_sign=str(audit["phi_z_sign"]),
                support_translation=int(relation["support_translation"]),
                eta_radius=eta_radius,
            )

            detail_rows.append(
                {
                    "n": case.n,
                    "u": case.u,
                    "baseline_row": baseline_row_label,
                    "parent_P": case.parent_p,
                    "parent_J": case.parent_j,
                    "Delta": "" if delta_param is None else delta_param,
                    "delta": defect,
                    "p_anchor": phase_p,
                    "t_anchor": comparison_t,
                    "h": h,
                    "interval_valid": audit["interval_valid"],
                    "alpha": audit["alpha"],
                    "beta": audit["beta"],
                    "alpha_minus_beta": audit["alpha_minus_beta"],
                    "lower_source": audit["lower_source"],
                    "upper_source": audit["upper_source"],
                    "lower_source_origin": audit["lower_source_origin"],
                    "upper_source_origin": audit["upper_source_origin"],
                    "lower_winner_type": audit["lower_winner_type"],
                    "lower_winner_t_values": "" if not audit["lower_winner_t_values"] else jsonish(audit["lower_winner_t_values"]),
                    "upper_winner_type": audit["upper_winner_type"],
                    "PhiZ": audit["phi_z"],
                    "phi_z_sign": audit["phi_z_sign"],
                    "selector_gap": audit["selector_gap"],
                    "support_translation": relation["support_translation"],
                    "nearest_support_q": relation["nearest_support_q"],
                    "nearest_support_j": relation["nearest_support_j"],
                    "wall_delta": relation["wall_delta"],
                    "wall_class": relation["wall_class"],
                    "local_word": relation["local_word"],
                    "residue_state": audit["residue_state"],
                    "cocycle_state": audit["cocycle_state"],
                    "baseline_active_same_h": int(h in baseline_active_h.get((case.parent_p, case.parent_j), set())),
                    "nearby_anchor_hits": "" if not nearby_hits else jsonish(nearby_hits),
                    "immediate_gate_cause": immediate_gate_cause,
                    "failure_flags": jsonish(flags),
                    "failure_class": choose_failure_class(flags=flags),
                }
            )

            if progress:
                print(
                    f"[fail-audit-h] n={case.n} u={case.u} h={h} {h_index}/{len(h_values)} "
                    f"interval_valid={audit['interval_valid']} nearby_hits={len(nearby_hits)} "
                    f"failure_class={choose_failure_class(flags=flags)} immediate_cause={immediate_gate_cause}",
                    file=sys.stderr,
                    flush=True,
                )

        if progress:
            active_h_count = len(row_active_h.get((case.n, case.u), set()))
            nearby_hit_count = len(row_nearby_hits.get((case.n, case.u), set()))
            print(
                f"[fail-audit-case-done] n={case.n} u={case.u} active_h_count={active_h_count} "
                f"nearby_anchor_hit_count={nearby_hit_count}",
                file=sys.stderr,
                flush=True,
            )

    summary_rows: list[dict[str, object]] = []
    for case in filtered_cases:
        active_h_values = sorted(row_active_h.get((case.n, case.u), set()))
        nearby_hits = sorted(row_nearby_hits.get((case.n, case.u), set()))
        row_items = [row for row in detail_rows if int(row["n"]) == case.n and int(row["u"]) == case.u]
        class_counts: dict[str, int] = {}
        gate_counts: dict[str, int] = {}
        lower_origin_counts: dict[str, int] = {}
        upper_origin_counts: dict[str, int] = {}
        alpha_minus_beta_values: list[int] = []
        for row in row_items:
            class_counts[str(row["failure_class"])] = class_counts.get(str(row["failure_class"]), 0) + 1
            gate_counts[str(row["immediate_gate_cause"])] = gate_counts.get(str(row["immediate_gate_cause"]), 0) + 1
            lower_origin = str(row["lower_source_origin"])
            upper_origin = str(row["upper_source_origin"])
            if lower_origin:
                lower_origin_counts[lower_origin] = lower_origin_counts.get(lower_origin, 0) + 1
            if upper_origin:
                upper_origin_counts[upper_origin] = upper_origin_counts.get(upper_origin, 0) + 1
            if row["alpha_minus_beta"] != "":
                alpha_minus_beta_values.append(int(row["alpha_minus_beta"]))
        summary_rows.append(
            {
                "n": case.n,
                "u": case.u,
                "baseline_row": "" if (case.parent_p, case.parent_j) not in baseline_by_parent else f"{baseline_by_parent[(case.parent_p, case.parent_j)].n}:{baseline_by_parent[(case.parent_p, case.parent_j)].u}",
                "parent_P": case.parent_p,
                "parent_J": case.parent_j,
                "Delta": "" if defect_delta_parameter(defect=case.parent_j * case.n - case.parent_p * case.u, parent_p=case.parent_p) is None else defect_delta_parameter(defect=case.parent_j * case.n - case.parent_p * case.u, parent_p=case.parent_p),
                "delta": case.parent_j * case.n - case.parent_p * case.u,
                "active_h_count": len(active_h_values),
                "active_h_values": jsonish(active_h_values),
                "nearby_anchor_hit_count": len(nearby_hits),
                "nearby_anchor_hits": jsonish(nearby_hits),
                "alpha_minus_beta_min": "" if not alpha_minus_beta_values else min(alpha_minus_beta_values),
                "alpha_minus_beta_max": "" if not alpha_minus_beta_values else max(alpha_minus_beta_values),
                "lower_source_origin_counts": jsonish(lower_origin_counts),
                "upper_source_origin_counts": jsonish(upper_origin_counts),
                "immediate_gate_counts": jsonish(gate_counts),
                "failure_class_counts": jsonish(class_counts),
            }
        )

    detail_rows.sort(key=lambda row: (int(row["parent_P"]), int(row["parent_J"]), int(row["delta"]), int(row["h"])))
    summary_rows.sort(key=lambda row: (int(row["parent_P"]), int(row["parent_J"]), int(row["delta"])))
    return detail_rows, summary_rows


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--max-h", type=int, default=64)
    parser.add_argument("--h-values", default="")
    parser.add_argument("--include-rows", default="")
    parser.add_argument("--eta-radius", type=int, default=2)
    parser.add_argument("--theta-radius", type=int, default=2)
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    parser.add_argument("--progress", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    include_rows = parse_row_filter(args.include_rows)
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(0, args.max_h + 1))

    detail_rows, summary_rows = build_rows(
        cases_spec=args.cases,
        h_values=h_values,
        include_rows=include_rows,
        eta_radius=args.eta_radius,
        theta_radius=args.theta_radius,
        progress=args.progress,
    )
    detail_path = args.output_prefix.parent / f"{args.output_prefix.name}_detail.csv"
    summary_path = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    append_csv_rows(detail_path, detail_rows)
    append_csv_rows(summary_path, summary_rows)

    print(f"detail_written={detail_path}")
    print(f"rows_written={summary_path}")
    print(f"detail_row_count={len(detail_rows)}")
    print(f"row_summary_count={len(summary_rows)}")


if __name__ == "__main__":
    main()
