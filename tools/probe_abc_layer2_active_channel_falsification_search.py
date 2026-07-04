"""Adaptive ABC Layer 2 active-channel falsification / elimination scout."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_ab_sturmian_layer import DEFAULT_CENTERED_GATE
from tools.probe_abc_layer2_active_channel_failure_audit import (
    build_entrance_context,
    candidate_interval_audit,
    choose_failure_class,
    choose_immediate_gate_cause,
    find_nearby_anchor_hits,
    nearest_support_relation,
    phase_thresholds,
)
from tools.probe_abc_layer2_p1_endpoint_spectrum import (
    build_row_static,
    parse_cases_spec,
    parse_row_filter,
)

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/abc_layer2_active_channel_falsification_search_20260703"
DEFAULT_CASES = (
    "4701:2966:1054:665,"
    "14177:8943:1054:665,"
    "22619:14270:1054:665,"
    "28373:17898:1054:665,"
    "45807:28899:1054:665"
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


def sparse_gap_cover(*, start: int, stop: int, budget: int) -> tuple[int, ...]:
    if stop < start or budget <= 0:
        return ()
    chosen = {start, stop}
    while len(chosen) < min(budget, stop - start + 1):
        ordered = sorted(chosen)
        best_gap: tuple[int, int] | None = None
        best_width = -1
        for left, right in zip(ordered, ordered[1:]):
            if right - left <= 1:
                continue
            width = right - left
            if width > best_width:
                best_gap = (left, right)
                best_width = width
        if best_gap is None:
            break
        left, right = best_gap
        chosen.add((left + right) // 2)
    return tuple(sorted(chosen))


def scout_h_values(*, max_h: int, front_span: int, tail_budget: int) -> tuple[int, ...]:
    if max_h < 0:
        raise ValueError("max_h must be nonnegative")
    dense_stop = min(front_span, max_h)
    values = list(range(0, dense_stop + 1))
    if dense_stop < max_h:
        values.extend(sparse_gap_cover(start=dense_stop + 1, stop=max_h, budget=tail_budget))
    return tuple(dict.fromkeys(values))


def dense_refine_h_values(*, witness_h: int, max_h: int, dense_radius: int) -> tuple[int, ...]:
    lower = max(0, witness_h - dense_radius)
    upper = min(max_h, witness_h + dense_radius)
    return tuple(range(lower, upper + 1))


def classify_probe_outcome(*, defect: int, counterexample_found: bool, all_alpha_gt_beta: bool) -> str:
    if defect == 1:
        return "baseline_alive_control" if counterexample_found else "baseline_unexpectedly_dead"
    if counterexample_found:
        return "counterexample_found"
    if all_alpha_gt_beta:
        return "eliminated_alpha_gt_beta"
    return "eliminated_other_failure_shape"


def sample_case(  # noqa: C901
    *,
    n: int,
    u: int,
    parent_p: int,
    parent_j: int,
    scout_values: tuple[int, ...],
    max_h: int,
    eta_radius: int,
    theta_radius: int,
    dense_radius: int,
    progress: bool,
) -> tuple[list[dict[str, object]], dict[str, object]]:
    row_static = build_row_static(n, u)
    defect = parent_j * n - parent_p * u
    phase_p = parent_p + 2
    comparison_t = 2
    relation = nearest_support_relation(n=n, u=u, phase_p=phase_p)
    thresholds = phase_thresholds(
        row_static.fixed_points,
        ab_floor=row_static.floor_coordinate,
        epsilon=DEFAULT_CENTERED_GATE / n,
    )

    detail_rows: list[dict[str, object]] = []
    seen_h: set[int] = set()
    counterexample_h: int | None = None
    all_alpha_gt_beta = True

    def evaluate(h: int, *, stage: str) -> None:
        nonlocal counterexample_h, all_alpha_gt_beta
        if h in seen_h:
            return
        seen_h.add(h)
        entrance_context = build_entrance_context(
            word=row_static.word,
            entrance=(phase_p + h) % n,
            floor_coordinate=row_static.floor_coordinate,
            threshold_pairs=thresholds,
        )
        audit = candidate_interval_audit(
            phase_p=phase_p,
            comparison_t=comparison_t,
            entrance_context=entrance_context,
        )
        nearby_hits = find_nearby_anchor_hits(
            n=n,
            parent_p=parent_p,
            eta_radius=eta_radius,
            theta_radius=theta_radius,
            entrance_context=entrance_context,
        )
        flags: list[str] = []
        if int(audit["interval_valid"]) != 1:
            alpha_value = audit["alpha"]
            beta_value = audit["beta"]
            if alpha_value != "" and beta_value != "" and int(alpha_value) > int(beta_value):
                flags.append("alpha_gt_beta")
            else:
                all_alpha_gt_beta = False
        else:
            flags.append("parent_anchor_survives")
            counterexample_h = h if defect != 1 else counterexample_h
            all_alpha_gt_beta = False
        if nearby_hits:
            flags.append("nearby_anchor_appears")
            counterexample_h = h if defect != 1 else counterexample_h
            all_alpha_gt_beta = False
        immediate_gate_cause = choose_immediate_gate_cause(
            interval_valid=int(audit["interval_valid"]),
            lower_winner_type=str(audit["lower_winner_type"]),
            upper_winner_type=str(audit["upper_winner_type"]),
            phi_z_sign=str(audit["phi_z_sign"]),
            support_translation=int(relation["support_translation"]),
            eta_radius=eta_radius,
        )
        if immediate_gate_cause != "alpha_gt_beta":
            all_alpha_gt_beta = False
            if defect != 1 and counterexample_h is None:
                counterexample_h = h
        detail_rows.append(
            {
                "n": n,
                "u": u,
                "parent_P": parent_p,
                "parent_J": parent_j,
                "delta": defect,
                "h": h,
                "stage": stage,
                "interval_valid": audit["interval_valid"],
                "alpha": audit["alpha"],
                "beta": audit["beta"],
                "alpha_minus_beta": audit["alpha_minus_beta"],
                "lower_source_origin": audit["lower_source_origin"],
                "upper_source_origin": audit["upper_source_origin"],
                "lower_winner_type": audit["lower_winner_type"],
                "upper_winner_type": audit["upper_winner_type"],
                "PhiZ": audit["phi_z"],
                "phi_z_sign": audit["phi_z_sign"],
                "selector_gap": audit["selector_gap"],
                "support_translation": relation["support_translation"],
                "wall_class": relation["wall_class"],
                "nearby_anchor_hits": "" if not nearby_hits else jsonish(nearby_hits),
                "immediate_gate_cause": immediate_gate_cause,
                "failure_flags": jsonish(flags),
                "failure_class": choose_failure_class(flags=flags),
            }
        )
        if progress:
            print(
                f"[falsify-h] n={n} u={u} h={h} stage={stage} "
                f"interval_valid={audit['interval_valid']} nearby_hits={len(nearby_hits)} "
                f"cause={immediate_gate_cause}",
                file=sys.stderr,
                flush=True,
            )

    for h in scout_values:
        evaluate(h, stage="scout")
        if defect != 1 and counterexample_h is not None:
            break

    if defect != 1 and counterexample_h is not None:
        for h in dense_refine_h_values(witness_h=counterexample_h, max_h=max_h, dense_radius=dense_radius):
            evaluate(h, stage="refine")

    detail_rows.sort(key=lambda row: (int(row["h"]), str(row["stage"])))
    alpha_values = [int(row["alpha_minus_beta"]) for row in detail_rows if row["alpha_minus_beta"] != ""]
    sampled_h_values = [int(row["h"]) for row in detail_rows]
    counterexample_found = any(
        int(row["interval_valid"]) == 1 or str(row["nearby_anchor_hits"]) not in ("", "[]")
        for row in detail_rows
    )
    summary_row = {
        "n": n,
        "u": u,
        "parent_P": parent_p,
        "parent_J": parent_j,
        "delta": defect,
        "sampled_h_count": len(sampled_h_values),
        "sampled_h_values": jsonish(sampled_h_values),
        "counterexample_found": int(counterexample_found),
        "counterexample_h": "" if counterexample_h is None else counterexample_h,
        "alpha_minus_beta_min": "" if not alpha_values else min(alpha_values),
        "alpha_minus_beta_max": "" if not alpha_values else max(alpha_values),
        "all_alpha_gt_beta": int(all_alpha_gt_beta),
        "probe_outcome": classify_probe_outcome(
            defect=defect,
            counterexample_found=counterexample_found or defect == 1,
            all_alpha_gt_beta=all_alpha_gt_beta,
        ),
    }
    return detail_rows, summary_row


def build_rows(
    *,
    cases_spec: str,
    include_rows: set[tuple[int, int]] | None,
    max_h: int,
    front_span: int,
    tail_budget: int,
    eta_radius: int,
    theta_radius: int,
    dense_radius: int,
    progress: bool = False,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    cases = parse_cases_spec(cases_spec)
    scout_values = scout_h_values(max_h=max_h, front_span=front_span, tail_budget=tail_budget)
    detail_rows: list[dict[str, object]] = []
    summary_rows: list[dict[str, object]] = []
    filtered_cases = [
        case for case in cases if include_rows is None or (case.n, case.u) in include_rows
    ]
    for case_index, case in enumerate(filtered_cases, start=1):
        if progress:
            print(
                f"[falsify-case-start] {case_index}/{len(filtered_cases)} n={case.n} u={case.u} "
                f"scout_count={len(scout_values)} max_h={max_h}",
                file=sys.stderr,
                flush=True,
            )
        case_detail, case_summary = sample_case(
            n=case.n,
            u=case.u,
            parent_p=case.parent_p,
            parent_j=case.parent_j,
            scout_values=scout_values,
            max_h=max_h,
            eta_radius=eta_radius,
            theta_radius=theta_radius,
            dense_radius=dense_radius,
            progress=progress,
        )
        detail_rows.extend(case_detail)
        summary_rows.append(case_summary)
        if progress:
            print(
                f"[falsify-case-done] n={case.n} u={case.u} outcome={case_summary['probe_outcome']} "
                f"sampled_h_count={case_summary['sampled_h_count']}",
                file=sys.stderr,
                flush=True,
            )
    detail_rows.sort(key=lambda row: (int(row["parent_P"]), int(row["delta"]), int(row["h"]), str(row["stage"])))
    summary_rows.sort(key=lambda row: (int(row["parent_P"]), int(row["delta"])))
    return detail_rows, summary_rows


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--include-rows", default="")
    parser.add_argument("--max-h", type=int, default=256)
    parser.add_argument("--front-span", type=int, default=8)
    parser.add_argument("--tail-budget", type=int, default=12)
    parser.add_argument("--eta-radius", type=int, default=1)
    parser.add_argument("--theta-radius", type=int, default=1)
    parser.add_argument("--dense-radius", type=int, default=2)
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    parser.add_argument("--progress", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    include_rows = parse_row_filter(args.include_rows)
    detail_rows, summary_rows = build_rows(
        cases_spec=args.cases,
        include_rows=include_rows,
        max_h=args.max_h,
        front_span=args.front_span,
        tail_budget=args.tail_budget,
        eta_radius=args.eta_radius,
        theta_radius=args.theta_radius,
        dense_radius=args.dense_radius,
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
