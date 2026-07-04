"""Targeted ABC Layer 2 P3 defect mechanism audit."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer2_p1_endpoint_spectrum import (
    CaseSpec,
    build_case_rows,
    parse_cases_spec,
    parse_h_values,
    parse_row_filter,
)
from tools.probe_abc_layer2_p2_slack_difference import build_rows as build_p2_rows

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/abc_layer2_p3_defect_mechanism_20260703"
DEFAULT_CASES = "149:94:84:53,485:306:84:53,1997:1259:84:53,3929:2477:84:53,7205:4545:84:53"


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def parse_delta(value: object) -> int:
    if value in ("", None):
        return 0
    return int(value)


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def build_reference_baseline_map(cases: tuple[CaseSpec, ...]) -> dict[tuple[int, int], CaseSpec]:
    grouped: dict[tuple[int, int], list[CaseSpec]] = {}
    for case in cases:
        defect = case.parent_j * case.n - case.parent_p * case.u
        if defect != 1:
            continue
        grouped.setdefault((case.parent_p, case.parent_j), []).append(case)
    return {
        key: max(items, key=lambda case: case.n)
        for key, items in grouped.items()
    }


def support_relation(summary_row: dict[str, object]) -> str:
    if int(summary_row["support_adjacent_flag"]) == 0:
        return "nonadjacent"
    return f"adjacent:{summary_row['wall_class']}"


def build_summary_maps(
    *,
    cases: tuple[CaseSpec, ...],
    h_values: tuple[int, ...],
    include_rows: set[tuple[int, int]] | None,
) -> dict[tuple[int, int, int], dict[str, object]]:
    summary_map: dict[tuple[int, int, int], dict[str, object]] = {}
    filtered_cases = [
        case
        for case in cases
        if include_rows is None or (case.n, case.u) in include_rows
    ]
    for case in filtered_cases:
        _detail_rows, summary_rows = build_case_rows(
            case=case,
            h_values=h_values,
            gap_threshold=0,
            include_competition_rows=False,
        )
        for row in summary_rows:
            summary_map[(int(row["n"]), int(row["u"]), int(row["h"]))] = row
    return summary_map


def build_detail_rows_from_inputs(
    *,
    slack_rows: list[dict[str, object]],
    summary_map: dict[tuple[int, int, int], dict[str, object]],
    baseline_map: dict[tuple[int, int], CaseSpec],
) -> list[dict[str, object]]:
    slack_index = {
        (int(row["n"]), int(row["u"]), int(row["h"])): row
        for row in slack_rows
    }
    detail_rows: list[dict[str, object]] = []

    for defect_row in slack_rows:
        delta_value = parse_delta(defect_row["Delta"])
        if delta_value <= 0:
            continue
        parent_key = (int(defect_row["parent_P"]), int(defect_row["parent_J"]))
        baseline_case = baseline_map.get(parent_key)
        if baseline_case is None:
            continue
        h_value = int(defect_row["h"])
        baseline_key = (baseline_case.n, baseline_case.u, h_value)
        baseline_slack = slack_index.get(baseline_key)
        defect_summary = summary_map.get((int(defect_row["n"]), int(defect_row["u"]), h_value))
        baseline_summary = summary_map.get(baseline_key)
        if baseline_slack is None or defect_summary is None or baseline_summary is None:
            continue

        lower_baseline = str(baseline_summary["winning_lower_type"])
        upper_baseline = str(baseline_summary["winning_upper_type"])
        lower_defect = str(defect_summary["winning_lower_type"])
        upper_defect = str(defect_summary["winning_upper_type"])

        detail_rows.append(
            {
                "row": f"{defect_row['n']}:{defect_row['u']}",
                "baseline_row": f"{baseline_case.n}:{baseline_case.u}",
                "parent_P": int(defect_row["parent_P"]),
                "parent_J": int(defect_row["parent_J"]),
                "Delta": delta_value,
                "delta": int(defect_row["delta"]),
                "h": h_value,
                "endpoint_changed": int(
                    lower_baseline != lower_defect or upper_baseline != upper_defect
                ),
                "lower_winner": lower_defect,
                "upper_winner": upper_defect,
                "PhiZ_baseline": str(baseline_slack["PhiZ"]),
                "PhiZ_defect": str(defect_row["PhiZ"]),
                "PhiZ_drop": str(
                    Fraction(
                        int(baseline_slack["PhiZ_num"]) * int(defect_row["PhiZ_den"])
                        - int(defect_row["PhiZ_num"]) * int(baseline_slack["PhiZ_den"])
                        ,
                        int(baseline_slack["PhiZ_den"]) * int(defect_row["PhiZ_den"]),
                    )
                ),
                "selector_gap_baseline": int(baseline_slack["G=tau-W"]),
                "selector_gap_defect": int(defect_row["G=tau-W"]),
                "support_relation_baseline": support_relation(baseline_summary),
                "support_relation_defect": support_relation(defect_summary),
            }
        )
    detail_rows.sort(key=lambda row: (row["parent_P"], row["parent_J"], row["Delta"], row["h"], row["row"]))
    return detail_rows


def build_availability_rows(
    *,
    cases: tuple[CaseSpec, ...],
    slack_rows: list[dict[str, object]],
    baseline_map: dict[tuple[int, int], CaseSpec],
) -> list[dict[str, object]]:
    slack_h_index: dict[tuple[int, int], set[int]] = {}
    for row in slack_rows:
        slack_h_index.setdefault((int(row["n"]), int(row["u"])), set()).add(int(row["h"]))

    rows: list[dict[str, object]] = []
    for case in cases:
        defect = case.parent_j * case.n - case.parent_p * case.u
        delta_value = defect - 1
        parent_key = (case.parent_p, case.parent_j)
        baseline_case = baseline_map.get(parent_key)
        emitted_h = sorted(slack_h_index.get((case.n, case.u), set()))
        baseline_h = [] if baseline_case is None else sorted(slack_h_index.get((baseline_case.n, baseline_case.u), set()))
        overlap_h = sorted(set(emitted_h) & set(baseline_h))
        rows.append(
            {
                "row": f"{case.n}:{case.u}",
                "parent_P": case.parent_p,
                "parent_J": case.parent_j,
                "determinant_defect": defect,
                "Delta": "" if defect == 1 else (delta_value // case.parent_p if delta_value % case.parent_p == 0 else ""),
                "baseline_row": "" if baseline_case is None else f"{baseline_case.n}:{baseline_case.u}",
                "is_baseline": int(defect == 1),
                "emitted_h_count": len(emitted_h),
                "emitted_h_values": jsonish(emitted_h),
                "baseline_h_count": len(baseline_h),
                "overlap_h_count": len(overlap_h),
                "overlap_h_values": jsonish(overlap_h),
            }
        )
    rows.sort(key=lambda row: (row["parent_P"], row["parent_J"], row["determinant_defect"], row["row"]))
    return rows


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
    cases = parse_cases_spec(args.cases)
    include_rows = parse_row_filter(args.include_rows)
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(0, args.max_h + 1))

    filtered_cases = tuple(
        case for case in cases
        if include_rows is None or (case.n, case.u) in include_rows
    )
    baseline_map = build_reference_baseline_map(filtered_cases)
    slack_rows = build_p2_rows(
        cases_spec=",".join(f"{case.n}:{case.u}:{case.parent_p}:{case.parent_j}" for case in filtered_cases),
        h_values=h_values,
        include_rows=None,
    )
    summary_map = build_summary_maps(
        cases=filtered_cases,
        h_values=h_values,
        include_rows=None,
    )
    detail_rows = build_detail_rows_from_inputs(
        slack_rows=slack_rows,
        summary_map=summary_map,
        baseline_map=baseline_map,
    )
    availability_rows = build_availability_rows(
        cases=filtered_cases,
        slack_rows=slack_rows,
        baseline_map=baseline_map,
    )

    detail_path = args.output_prefix.parent / f"{args.output_prefix.name}_detail.csv"
    availability_path = args.output_prefix.parent / f"{args.output_prefix.name}_availability.csv"
    if detail_rows:
        append_csv_rows(detail_path, detail_rows)
    else:
        detail_path.parent.mkdir(parents=True, exist_ok=True)
        detail_path.write_text(
            "row,baseline_row,parent_P,parent_J,Delta,delta,h,endpoint_changed,"
            "lower_winner,upper_winner,PhiZ_baseline,PhiZ_defect,PhiZ_drop,"
            "selector_gap_baseline,selector_gap_defect,support_relation_baseline,"
            "support_relation_defect\n"
        )
    append_csv_rows(availability_path, availability_rows)

    print(f"detail_written={detail_path}")
    print(f"availability_written={availability_path}")
    print(f"detail_row_count={len(detail_rows)}")
    print(f"availability_row_count={len(availability_rows)}")


if __name__ == "__main__":
    main()
