"""Targeted ABC Layer 2 P6 two-determinant / two-strip diagnostic."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import bisect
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

from tools.probe_abc_layer2_p1_endpoint_spectrum import (
    build_row_static,
    build_case_rows,
    parse_cases_spec,
    parse_h_values,
    parse_row_filter,
)
from tools.probe_floor_phase_selector import ab_support_positions

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/abc_layer2_p6_two_determinant_20260702"
DEFAULT_CASES = (
    "149:94:84:53,"
    "485:306:84:53,"
    "1539:971:1054:665,"
    "4701:2966:1054:665,"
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


def contact_source_priority(source: str) -> int:
    if source == "primary-support":
        return 2
    if source == "wall-neighbor":
        return 1
    return 0


def nearest_support_indices(
    support_positions: tuple[int, ...],
    *,
    target_q: int,
    radius: int,
) -> tuple[int, ...]:
    if not support_positions:
        return ()
    insertion = bisect.bisect_left(support_positions, target_q)
    candidates: list[tuple[int, int]] = []
    start = max(0, insertion - radius - 1)
    stop = min(len(support_positions), insertion + radius + 1)
    for index in range(start, stop):
        candidates.append((abs(support_positions[index] - target_q), abs(index - insertion), index))
    candidates.sort()
    ordered: list[int] = []
    seen: set[int] = set()
    for _, _, index in candidates:
        if index not in seen:
            ordered.append(index)
            seen.add(index)
    return tuple(ordered)


def classify_contact_source(*, primary_index: int | None, secondary_index: int, target_q: int, secondary_q: int) -> str:
    if primary_index is not None:
        distance = abs(secondary_index - primary_index)
        if distance == 0:
            return "primary-support"
        if distance == 1:
            return "wall-neighbor"
        return "support-neighbor"
    if abs(secondary_q - target_q) <= 1:
        return "nearest-support"
    return "support-search"


def contradiction_margin_score(*, n: int, u: int, j1: int, p1: int, delta1: int, j2: int, p2: int, delta2: int) -> int:
    lambda_value = j1 * p2 - j2 * p1
    if lambda_value == 0:
        return 0
    n_rhs = abs(p2 * delta1 - p1 * delta2)
    u_rhs = abs(j2 * delta1 - j1 * delta2)
    return min(abs(lambda_value) * n - n_rhs, abs(lambda_value) * u - u_rhs)


def build_diagnostic_rows(
    *,
    cases_spec: str,
    h_values: tuple[int, ...],
    gap_threshold: int,
    support_radius: int,
    include_rows: set[tuple[int, int]] | None,
    progress: bool = False,
    summary_only_min_n: int = 0,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    cases = parse_cases_spec(cases_spec)
    rows: list[dict[str, object]] = []
    summary_rows: list[dict[str, object]] = []

    filtered_cases = [
        case
        for case in cases
        if include_rows is None or (case.n, case.u) in include_rows
    ]
    for case_index, case in enumerate(filtered_cases, start=1):
        if progress:
            print(
                f"[p6-case-start] {case_index}/{len(filtered_cases)} "
                f"n={case.n} u={case.u} h_count={len(h_values)}",
                file=sys.stderr,
                flush=True,
            )
        case_contact_rows = 0
        for h_index, h in enumerate(h_values, start=1):
            include_competition_rows = summary_only_min_n <= 0 or case.n < summary_only_min_n
            detail_rows, cell_rows = build_case_rows(
                case=case,
                h_values=(h,),
                gap_threshold=gap_threshold,
                include_competition_rows=include_competition_rows,
            )
            detail_by_cell: dict[tuple[int, int, int], list[dict[str, object]]] = {}
            for row in detail_rows:
                key = (int(row["n"]), int(row["u"]), int(row["h"]))
                detail_by_cell.setdefault(key, []).append(row)

            if progress:
                print(
                    f"[p6-h-start] n={case.n} u={case.u} h={h} "
                    f"cell_batch={len(cell_rows)} detail_batch={len(detail_rows)} "
                    f"{h_index}/{len(h_values)}",
                    file=sys.stderr,
                    flush=True,
                )

            for cell in cell_rows:
                key = (int(cell["n"]), int(cell["u"]), int(cell["h"]))
                phase_rows = detail_by_cell.get(key, [])
                near_t_records: list[tuple[int, int]] = []
                for row in phase_rows:
                    if int(row["is_lower_winner_t"]) or int(row["is_upper_winner_t"]):
                        continue
                    gap_candidates: list[int] = []
                    if isinstance(row["lower_gap_to_winner"], int) and int(row["lower_gap_to_winner"]) <= gap_threshold:
                        gap_candidates.append(int(row["lower_gap_to_winner"]))
                    if isinstance(row["upper_gap_to_winner"], int) and int(row["upper_gap_to_winner"]) <= gap_threshold:
                        gap_candidates.append(int(row["upper_gap_to_winner"]))
                    if gap_candidates:
                        near_t_records.append(
                            (
                                int(row["comparison_t"]),
                                min(gap_candidates),
                                str(row.get("near_t_source_class", "")),
                            )
                        )
                near_t_records.sort(key=lambda item: (item[1], item[0]))
                near_t_values = [item[0] for item in near_t_records]
                best_near_t = "" if not near_t_records else near_t_records[0][0]
                best_near_gap = "" if not near_t_records else near_t_records[0][1]
                best_near_source_class = "" if not near_t_records else near_t_records[0][2]

                n = int(cell["n"])
                u = int(cell["u"])
                phase_p = int(cell["phase_p"])
                h = int(cell["h"])
                parent_p = int(cell["parent_P"])
                parent_j = int(cell["parent_J"])
                delta1 = int(cell["determinant_defect"])
                support_positions = build_row_static(n, u).support_positions
                target_q = phase_p - 1
                primary_index = support_positions.index(target_q) if target_q in support_positions else None
                candidate_indices = nearest_support_indices(
                    support_positions,
                    target_q=target_q,
                    radius=support_radius,
                )
                candidate_rows: list[dict[str, object]] = []
                for secondary_index in candidate_indices:
                    secondary_q = support_positions[secondary_index]
                    secondary_j = secondary_index - 1
                    secondary_p = secondary_q - 1
                    delta2 = secondary_j * n - secondary_p * u
                    lambda_value = parent_j * secondary_p - secondary_j * parent_p
                    independent_contact = int(lambda_value != 0)
                    same_ray_flag = int(lambda_value == 0)
                    source = classify_contact_source(
                        primary_index=primary_index,
                        secondary_index=secondary_index,
                        target_q=target_q,
                        secondary_q=secondary_q,
                    )
                    contradiction_margin = contradiction_margin_score(
                        n=n,
                        u=u,
                        j1=parent_j,
                        p1=parent_p,
                        delta1=delta1,
                        j2=secondary_j,
                        p2=secondary_p,
                        delta2=delta2,
                    )
                    candidate_rows.append(
                        {
                            "n": n,
                            "u": u,
                            "parent_P": parent_p,
                            "parent_J": parent_j,
                            "determinant_defect": delta1,
                            "h": h,
                            "phase_p": phase_p,
                            "J1": parent_j,
                            "P1": parent_p,
                            "delta1": delta1,
                            "J2": secondary_j,
                            "P2": secondary_p,
                            "delta2": delta2,
                            "abs_delta2": abs(delta2),
                            "Lambda": lambda_value,
                            "abs_Lambda": abs(lambda_value),
                            "independent_contact": independent_contact,
                            "same_ray_flag": same_ray_flag,
                            "contact_source": source,
                            "contact_source_priority": contact_source_priority(source),
                            "endpoint_gap_source": "" if not near_t_values else jsonish(near_t_values),
                            "near_t_count": len(near_t_values),
                            "best_near_t": best_near_t,
                            "best_near_gap": best_near_gap,
                            "best_near_source_class": best_near_source_class,
                            "strip_a1": delta1,
                            "strip_b1": delta1,
                            "strip_a2": delta2,
                            "strip_b2": delta2,
                            "two_strip_width_estimate": 0,
                            "secondary_support_q": secondary_q,
                            "secondary_support_index": secondary_index,
                            "secondary_support_distance": abs(secondary_q - target_q),
                            "contradiction_margin": contradiction_margin,
                        }
                    )

                candidate_rows.sort(
                    key=lambda row: (
                        -int(row["independent_contact"]),
                        abs(int(row["delta2"])),
                        abs(int(row["Lambda"])),
                        -int(row["contact_source_priority"]),
                        int(row["secondary_support_distance"]),
                    )
                )
                for rank, row in enumerate(candidate_rows, start=1):
                    row["candidate_rank"] = rank
                    rows.append(row)

                candidate_row_count = len(candidate_rows)
                independent_count = sum(int(row["independent_contact"]) for row in candidate_rows)
                best_independent = next((row for row in candidate_rows if int(row["independent_contact"]) == 1), None)

                summary_rows.append(
                    {
                        "n": n,
                        "u": u,
                        "parent_P": parent_p,
                        "parent_J": parent_j,
                        "determinant_defect": delta1,
                        "h": h,
                        "phase_p": phase_p,
                        "primary_support_index": "" if primary_index is None else primary_index,
                        "near_t_values": "" if not near_t_values else jsonish(near_t_values),
                        "near_t_count": len(near_t_values),
                        "best_near_t": best_near_t,
                        "best_near_gap": best_near_gap,
                        "best_near_source_class": best_near_source_class,
                        "candidate_contact_count": candidate_row_count,
                        "independent_contact_count": independent_count,
                        "competition_rows_emitted": int(include_competition_rows),
                        "best_independent_J2": "" if best_independent is None else best_independent["J2"],
                        "best_independent_P2": "" if best_independent is None else best_independent["P2"],
                        "best_independent_delta2": "" if best_independent is None else best_independent["delta2"],
                        "best_independent_abs_delta2": "" if best_independent is None else best_independent["abs_delta2"],
                        "best_independent_Lambda": "" if best_independent is None else best_independent["Lambda"],
                        "best_independent_abs_Lambda": "" if best_independent is None else best_independent["abs_Lambda"],
                        "best_independent_source": "" if best_independent is None else best_independent["contact_source"],
                        "best_independent_contradiction_margin": "" if best_independent is None else best_independent["contradiction_margin"],
                    }
                )
                case_contact_rows += candidate_row_count
            if progress:
                print(
                    f"[p6-h-done] n={case.n} u={case.u} h={h} "
                    f"candidate_contacts={case_contact_rows}",
                    file=sys.stderr,
                    flush=True,
                )
        if progress:
            print(
                f"[p6-case-done] n={case.n} u={case.u} candidate_contacts={case_contact_rows}",
                file=sys.stderr,
                flush=True,
            )

    return rows, summary_rows


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--max-h", type=int, default=12)
    parser.add_argument("--h-values", default="")
    parser.add_argument("--gap-threshold", type=int, default=4)
    parser.add_argument("--support-radius", type=int, default=2)
    parser.add_argument("--include-rows", default="")
    parser.add_argument("--summary-only-min-n", type=int, default=0)
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(0, args.max_h + 1))
    include_rows = parse_row_filter(args.include_rows)

    detail_rows, summary_rows = build_diagnostic_rows(
        cases_spec=args.cases,
        h_values=h_values,
        gap_threshold=args.gap_threshold,
        support_radius=args.support_radius,
        include_rows=include_rows,
        progress=True,
        summary_only_min_n=args.summary_only_min_n,
    )
    detail_rows.sort(
        key=lambda row: (
            int(row["n"]),
            int(row["u"]),
            int(row["h"]),
            int(row["secondary_support_index"]),
        )
    )
    summary_rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"])))

    detail_path = args.output_prefix.parent / f"{args.output_prefix.name}_detail.csv"
    summary_path = args.output_prefix.parent / f"{args.output_prefix.name}_cells.csv"
    append_csv_rows(detail_path, detail_rows)
    append_csv_rows(summary_path, summary_rows)

    print(f"detail_written={detail_path}")
    print(f"cells_written={summary_path}")
    print(f"detail_row_count={len(detail_rows)}")
    print(f"cell_row_count={len(summary_rows)}")


if __name__ == "__main__":
    main()
