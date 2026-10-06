"""Targeted ABC Layer 2 P2 slack-difference table."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import sys
from dataclasses import dataclass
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
    build_transport_table_to_entrance,
    harmful_middle_shape,
    selector_metrics,
    source_family,
)
from tools.probe_abc_layer1_falsification import active_cell_intervals_for_candidates
from tools.probe_abc_layer2_p1_endpoint_spectrum import (
    CaseSpec,
    build_row_static,
    parse_cases_spec,
    parse_h_values,
    parse_row_filter,
)

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/abc_layer2_p2_slack_difference_20260703"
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
class SlackRecord:
    case: CaseSpec
    h: int
    delta: int
    delta_param: int | None
    phi_z: Fraction
    alpha: int
    beta: int
    width: int
    r_q: int
    tau: int
    gap: int
    residue_state: str
    cocycle_state: str
    endpoint_winners: str
    phase_p: int
    entrance_b: int
    pi_p: int
    pi_t: int
    ell_p: int
    ell_t: int
    offset_p: int
    offset_t: int
    comparison_t: int
    threshold_num: int
    threshold_den: int
    phi_z_num: int
    phi_z_den: int
    support_adjacent_flag: int


def fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def defect_delta_parameter(*, defect: int, parent_p: int) -> int | None:
    if parent_p <= 0 or defect < 1:
        return None
    defect_offset = defect - 1
    if defect_offset % parent_p != 0:
        return None
    return defect_offset // parent_p


def residue_state_text(*, q_residue: int, q_modulus: int, t_residue: int, t_modulus: int) -> str:
    return f"q:{q_residue}/{q_modulus};t:{t_residue}/{t_modulus}"


def cocycle_state_text(*, ell_p: int, odd_p: int, offset_p: int, ell_t: int, odd_t: int, offset_t: int) -> str:
    return f"p({ell_p},{odd_p},{offset_p});t({ell_t},{odd_t},{offset_t})"


def build_slack_records(
    *,
    cases_spec: str,
    h_values: tuple[int, ...],
    include_rows: set[tuple[int, int]] | None,
) -> list[SlackRecord]:
    cases = parse_cases_spec(cases_spec)
    records: list[SlackRecord] = []

    filtered_cases = [
        case
        for case in cases
        if include_rows is None or (case.n, case.u) in include_rows
    ]
    for case in filtered_cases:
        row_static = build_row_static(case.n, case.u)
        word = row_static.word
        floor_coordinate = row_static.floor_coordinate
        fixed_points = row_static.fixed_points
        phase_p = case.parent_p + 2
        comparison_t = 2
        epsilon = DEFAULT_CENTERED_GATE / case.n
        support_adjacent_flag = int((phase_p - 1) in row_static.support_positions)
        defect = case.parent_j * case.n - case.parent_p * case.u
        delta_param = defect_delta_parameter(defect=defect, parent_p=case.parent_p)

        threshold = (fixed_points[comparison_t] - floor_coordinate) - epsilon * floor_coordinate
        threshold_num = threshold.numerator
        threshold_den = threshold.denominator

        for h in h_values:
            entrance = (phase_p + h) % case.n
            intervals = active_cell_intervals_for_candidates(
                word,
                entrance=entrance,
                ab_values=fixed_points,
                ab_floor=floor_coordinate,
                floor_gate=DEFAULT_FLOOR_GATE,
                epsilon=epsilon,
                candidates=(phase_p,),
            )
            if not intervals:
                continue
            if len(intervals) != 1:
                raise ValueError(f"expected exactly one interval for row ({case.n},{case.u}) h={h}, got {len(intervals)}")

            interval = intervals[0]
            transports = build_transport_table_to_entrance(word, entrance=entrance)
            p_entry = transports[phase_p]
            t_entry = transports[comparison_t]
            alpha = int(interval["first"])
            beta = int(interval["last"])
            width = beta - alpha + 1
            shape = harmful_middle_shape(
                interval_first=alpha,
                interval_last=beta,
                ell=int(interval["ell"]),
                odd=int(interval["odd"]),
                offset=int(interval["offset"]),
            )
            selector = selector_metrics(
                interval_first=alpha,
                interval_last=beta,
                q_residue=int(shape["q_residue"]),
                q_modulus=int(shape["q_modulus"]),
            )

            a_pt = t_entry.pow2_ell * p_entry.pow3_odd - p_entry.pow2_ell * t_entry.pow3_odd
            b_pt = -t_entry.offset * p_entry.pow3_odd + p_entry.offset * t_entry.pow3_odd
            phi_z_num = a_pt * beta * threshold_den + b_pt * threshold_den - (t_entry.pow3_odd * p_entry.pow3_odd) * threshold_num
            phi_z_den = threshold_den
            phi_z = Fraction(phi_z_num, phi_z_den)

            lower_source = str(interval["lower_source"]) if interval["lower_source"] is not None else ""
            upper_source = str(interval["upper_source"]) if interval["upper_source"] is not None else ""
            lower_winner = source_family(lower_source or None)
            upper_winner = source_family(upper_source or None)

            records.append(
                SlackRecord(
                    case=case,
                    h=h,
                    delta=defect,
                    delta_param=delta_param,
                    phi_z=phi_z,
                    alpha=alpha,
                    beta=beta,
                    width=width,
                    r_q=int(shape["q_residue"]),
                    tau=int(selector["tau_p"]),
                    gap=int(selector["selector_gap"]),
                    residue_state=residue_state_text(
                        q_residue=int(shape["q_residue"]),
                        q_modulus=int(shape["q_modulus"]),
                        t_residue=int(shape["t_residue"]),
                        t_modulus=int(shape["t_modulus"]),
                    ),
                    cocycle_state=cocycle_state_text(
                        ell_p=p_entry.ell,
                        odd_p=p_entry.odd,
                        offset_p=p_entry.offset,
                        ell_t=t_entry.ell,
                        odd_t=t_entry.odd,
                        offset_t=t_entry.offset,
                    ),
                    endpoint_winners=f"lower:{lower_winner};upper:{upper_winner};t:{comparison_t}",
                    phase_p=phase_p,
                    entrance_b=entrance,
                    pi_p=p_entry.pow3_odd,
                    pi_t=t_entry.pow3_odd,
                    ell_p=p_entry.ell,
                    ell_t=t_entry.ell,
                    offset_p=p_entry.offset,
                    offset_t=t_entry.offset,
                    comparison_t=comparison_t,
                    threshold_num=threshold_num,
                    threshold_den=threshold_den,
                    phi_z_num=phi_z_num,
                    phi_z_den=phi_z_den,
                    support_adjacent_flag=support_adjacent_flag,
                )
            )
    return records


def build_rows(
    *,
    cases_spec: str,
    h_values: tuple[int, ...],
    include_rows: set[tuple[int, int]] | None,
) -> list[dict[str, object]]:
    records = build_slack_records(
        cases_spec=cases_spec,
        h_values=h_values,
        include_rows=include_rows,
    )
    rows: list[dict[str, object]] = []
    for record in records:
        rows.append(
            {
                "n": record.case.n,
                "u": record.case.u,
                "parent_P": record.case.parent_p,
                "parent_J": record.case.parent_j,
                "Delta": "" if record.delta_param is None else record.delta_param,
                "delta": record.delta,
                "h": record.h,
                "PhiZ": fraction_text(record.phi_z),
                "Delta_h_PhiZ": "",
                "Delta_delta_PhiZ": "",
                "alpha": record.alpha,
                "beta": record.beta,
                "W": record.width,
                "r_Q": record.r_q,
                "tau": record.tau,
                "G=tau-W": record.gap,
                "residue_state": record.residue_state,
                "cocycle_state": record.cocycle_state,
                "endpoint_winners": record.endpoint_winners,
                "phase_p": record.phase_p,
                "entrance_b": record.entrance_b,
                "comparison_t": record.comparison_t,
                "Pi_p": record.pi_p,
                "Pi_t": record.pi_t,
                "ell_p": record.ell_p,
                "ell_t": record.ell_t,
                "offset_p": record.offset_p,
                "offset_t": record.offset_t,
                "PhiZ_num": record.phi_z_num,
                "PhiZ_den": record.phi_z_den,
                "threshold_num": record.threshold_num,
                "threshold_den": record.threshold_den,
                "support_adjacent_flag": record.support_adjacent_flag,
            }
        )

    by_row: dict[tuple[int, int, int, int], list[dict[str, object]]] = {}
    by_parent_h: dict[tuple[int, int, int], list[dict[str, object]]] = {}
    for row in rows:
        by_row.setdefault((int(row["n"]), int(row["u"]), int(row["parent_P"]), int(row["parent_J"])), []).append(row)
        by_parent_h.setdefault((int(row["parent_P"]), int(row["parent_J"]), int(row["h"])), []).append(row)

    for items in by_row.values():
        items.sort(key=lambda row: int(row["h"]))
        previous: dict[str, object] | None = None
        for row in items:
            if previous is not None and int(row["h"]) == int(previous["h"]) + 1:
                delta_h = Fraction(int(row["PhiZ_num"]), int(row["PhiZ_den"])) - Fraction(
                    int(previous["PhiZ_num"]),
                    int(previous["PhiZ_den"]),
                )
                row["Delta_h_PhiZ"] = fraction_text(delta_h)
            previous = row

    for items in by_parent_h.values():
        items.sort(key=lambda row: int(row["delta"]))
        previous = None
        for row in items:
            if previous is not None:
                delta_delta = Fraction(int(row["PhiZ_num"]), int(row["PhiZ_den"])) - Fraction(
                    int(previous["PhiZ_num"]),
                    int(previous["PhiZ_den"]),
                )
                row["Delta_delta_PhiZ"] = fraction_text(delta_delta)
            previous = row

    rows.sort(key=lambda row: (int(row["parent_P"]), int(row["parent_J"]), int(row["delta"]), int(row["h"])))
    return rows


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
    parser.add_argument("--include-rows", default="")
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    include_rows = parse_row_filter(args.include_rows)
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(0, args.max_h + 1))

    rows = build_rows(
        cases_spec=args.cases,
        h_values=h_values,
        include_rows=include_rows,
    )
    output_path = args.output_prefix.parent / f"{args.output_prefix.name}.csv"
    append_csv_rows(output_path, rows)

    print(f"slack_written={output_path}")
    print(f"row_count={len(rows)}")
    print(f"case_count={len({(int(row['n']), int(row['u'])) for row in rows})}")
    print(f"winner_states={jsonish(sorted({str(row['endpoint_winners']) for row in rows}))}")


if __name__ == "__main__":
    main()
