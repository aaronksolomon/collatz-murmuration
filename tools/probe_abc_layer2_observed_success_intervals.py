"""Observed-row successful-root interval audit for ABC Layer 2."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_abc_layer2_christoffel_run_extremal_search import (
    RHO_STAR,
    local_context,
    root_margin,
    window_text,
)
from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows
from tools.probe_abc_layer2_forward_interval_gap import choose_common_chi
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values
from tools.probe_abc_layer2_reflected_ab_boundary import fast_cycle_coordinate_vector
from tools.probe_abc_layer2_run_cocycle_dominance import transition_skeleton
from tools.probe_abc_layer2_two_arc_green_frontier import parse_cases_spec

DEFAULT_CASES = "1997:1259:84:53"
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/observed_success_intervals_20260705")
TOL = 1e-12


def compact_ints(values: list[int], *, limit: int = 48) -> str:
    if len(values) <= limit:
        return ",".join(str(value) for value in values)
    return ",".join(str(value) for value in values[:limit]) + f",...;count={len(values)}"


def success_arcs(success_roots: list[int], m: int) -> list[tuple[int, int, int]]:
    if not success_roots:
        return []
    success = set(success_roots)
    if len(success) == m:
        return [(0, m - 1, m)]
    starts = [root for root in success_roots if (root - 1) % m not in success]
    arcs: list[tuple[int, int, int]] = []
    for start in starts:
        length = 1
        current = start
        while (current + 1) % m in success:
            current = (current + 1) % m
            length += 1
        arcs.append((start, current, length))
    return arcs


def arcs_text(arcs: list[tuple[int, int, int]]) -> str:
    return ";".join(f"{start}-{end}:len{length}" for start, end, length in arcs)


def containing_arc(root: int, arcs: list[tuple[int, int, int]], m: int) -> tuple[int, int, int, int, int]:
    for start, end, length in arcs:
        offset = (root - start) % m
        if offset < length:
            return start, end, length, offset, length - 1 - offset
    return -1, -1, 0, -1, -1


def nearest_failing(root: int, success_roots: list[int], m: int) -> tuple[int, int, int, int]:
    success = set(success_roots)
    before_dist = 1
    while before_dist <= m and (root - before_dist) % m in success:
        before_dist += 1
    after_dist = 1
    while after_dist <= m and (root + after_dist) % m in success:
        after_dist += 1
    before = (root - before_dist) % m if before_dist <= m else -1
    after = (root + after_dist) % m if after_dist <= m else -1
    return before, before_dist, after, after_dist


def centered_values(records: tuple[dict[str, object], ...]) -> list[float]:
    values = [0.0]
    for index in range(2 * len(records)):
        record = records[index % len(records)]
        values.append(values[-1] + int(record["b_run"]) - RHO_STAR * int(record["a_run"]))
    return values


def record_condition(values: list[float], root: int, m: int) -> bool:
    terminal = values[root + m]
    return all(terminal < values[root + t] - TOL for t in range(1, m))


def analyze_observed_case(
    *,
    case: tuple[int, int, int, int],
    h_values: tuple[int, ...],
) -> list[dict[str, object]]:
    n, u_defect, parent_p, parent_q = case
    p = parent_p + 2
    word = uniform_ab_parity_vector(n, u_defect)
    values = fast_cycle_coordinate_vector(word)
    chi_rab, operational_chi, common_chi_count, scratch = choose_common_chi(
        p=p,
        h_values=h_values,
        word=word,
        values=values,
    )
    rows: list[dict[str, object]] = []
    print(f"observed case={n}:{u_defect} h_count={len(h_values)}", flush=True)
    for item in scratch:
        h = int(item["h"])
        bits = item["bits"]
        q_h = (p + chi_rab - h) % n
        records = transition_skeleton(bits)
        m = len(records)
        phase_to_index = {int(record["phase"]): index for index, record in enumerate(records)}
        i_h = phase_to_index[q_h]
        c_values = centered_values(records)
        success_roots: list[int] = []
        record_roots: list[int] = []
        margins: list[float] = []
        for root in range(m):
            stats = root_margin(records, root)
            margin = float(stats["min_margin"])
            margins.append(margin)
            if margin > TOL:
                success_roots.append(root)
            if record_condition(c_values, root, m):
                record_roots.append(root)
        arcs = success_arcs(success_roots, m)
        arc_start, arc_end, arc_len, arc_offset, arc_dist_to_end = containing_arc(i_h, arcs, m)
        fail_before, fail_before_dist, fail_after, fail_after_dist = nearest_failing(i_h, success_roots, m)
        success_set = set(success_roots)
        fail_roots = [root for root in range(m) if root not in success_set]
        success_c = [c_values[root] for root in success_roots]
        fail_c = [c_values[root] for root in fail_roots]
        record_equiv = success_roots == record_roots
        dense_rank = 1 + sum(1 for margin in margins if margin > margins[i_h] + TOL)
        ordered_roots = sorted(range(m), key=lambda root: (-margins[root], root))
        ordinal_rank = ordered_roots.index(i_h) + 1
        tie_count = sum(1 for margin in margins if abs(margin - margins[i_h]) <= TOL)
        rows.append(
            {
                "n": n,
                "u": u_defect,
                "parent_P": parent_p,
                "parent_Q": parent_q,
                "h": h,
                "p": p,
                "Chi_rab": chi_rab,
                "operational_chi": operational_chi,
                "common_AtoB_chi_count": common_chi_count,
                "q_h": q_h,
                "i_h": i_h,
                "m": m,
                "i_h_local_context": local_context(bits, q_h),
                "i_h_window_15": window_text(bits, q_h, length=15),
                "success_root_count": len(success_roots),
                "success_roots": compact_ints(success_roots),
                "success_arcs": arcs_text(arcs),
                "success_arc_count": len(arcs),
                "i_h_in_success": int(i_h in success_set),
                "i_h_arc_start": arc_start,
                "i_h_arc_end": arc_end,
                "i_h_arc_len": arc_len,
                "i_h_arc_offset": arc_offset,
                "i_h_arc_dist_to_end": arc_dist_to_end,
                "nearest_fail_before": fail_before,
                "nearest_fail_before_dist": fail_before_dist,
                "nearest_fail_after": fail_after,
                "nearest_fail_after_dist": fail_after_dist,
                "C_i_h": f"{c_values[i_h]:.12g}",
                "C_i_h_plus_m": f"{c_values[i_h + m]:.12g}",
                "success_C_min": f"{min(success_c):.12g}" if success_c else "",
                "success_C_max": f"{max(success_c):.12g}" if success_c else "",
                "fail_C_min": f"{min(fail_c):.12g}" if fail_c else "",
                "fail_C_max": f"{max(fail_c):.12g}" if fail_c else "",
                "i_h_min_margin": f"{margins[i_h]:.12g}",
                "i_h_margin_dense_rank": dense_rank,
                "i_h_margin_ordinal_rank": ordinal_rank,
                "i_h_margin_tie_count": tie_count,
                "record_root_count": len(record_roots),
                "record_roots": compact_ints(record_roots),
                "success_equals_record_roots": int(record_equiv),
            }
        )
        print(
            "  "
            f"h={h} i_h={i_h} success={int(i_h in success_set)} "
            f"arc={arc_start}-{arc_end}:len{arc_len} "
            f"offset={arc_offset} rank={ordinal_rank}/{m} dense_rank={dense_rank} "
            f"record_equiv={int(record_equiv)}",
            flush=True,
        )
    return rows


def summary_markdown(rows: list[dict[str, object]], *, output_prefix: Path) -> str:
    return "\n".join(
        [
            "# Observed Successful-Root Interval Audit",
            "",
            f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
            f"Log: [{output_prefix.name}.log]({output_prefix.name}.log)",
            "",
            f"- samples: `{len(rows)}`",
            f"- `i_h` in success set: `{sum(int(row['i_h_in_success']) for row in rows)}/{len(rows)}`",
            "- success roots equal record-cut roots: "
            f"`{sum(int(row['success_equals_record_roots']) for row in rows)}/{len(rows)}`",
            "",
        ]
    ) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--h-values", default="")
    parser.add_argument("--max-h", type=int, default=8)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(args.max_h + 1))
    rows: list[dict[str, object]] = []
    for case in parse_cases_spec(args.cases):
        rows.extend(analyze_observed_case(case=case, h_values=h_values))
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(output_csv, rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows, output_prefix=args.output_prefix))
    print(f"rows_written={output_csv}", flush=True)
    print(f"summary_written={output_md}", flush=True)


if __name__ == "__main__":
    main()
