"""Multiplier-extremal diagnostic for ABC Layer 2 reflected cuts."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import math
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows, fraction_text
from tools.probe_abc_layer2_forward_interval_gap import approx_text, choose_common_chi
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values, parse_row_filter
from tools.probe_abc_layer2_p2_slack_difference import defect_delta_parameter
from tools.probe_abc_layer2_reflected_ab_boundary import fast_cycle_coordinate_vector, local_bits
from tools.probe_abc_layer2_run_cocycle_dominance import transition_skeleton
from tools.probe_abc_layer2_two_arc_green_frontier import parse_cases_spec

DEFAULT_CASES = "1997:1259:84:53"
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/multiplier_extremal_20260705")


def compact_ints(values: list[int], *, limit: int = 24) -> str:
    if len(values) <= limit:
        return ",".join(str(value) for value in values)
    return ",".join(str(value) for value in values[:limit]) + f",...;count={len(values)}"


def period_gcd(values: list[int]) -> int:
    if len(values) < 2:
        return 0
    result = 0
    previous = values[0]
    for value in values[1:]:
        result = gcd(result, value - previous)
        previous = value
    return result


def multiplier_extremal_stats(
    *,
    records: tuple[dict[str, object], ...],
    phi_values: tuple[Fraction, ...],
    i_h: int,
) -> dict[str, object]:
    m = len(records)
    phi_h = phi_values[i_h]
    total_gamma = Fraction(1)
    for record in records:
        total_gamma *= record["Gamma"]

    gamma = Fraction(1)
    source = Fraction(0)
    min_ratio: Fraction | None = None
    min_ratio_t = 0
    a_gt_p_hits = 0
    b_lt_one_hits = 0
    positive_g_hits = 0
    zero_g_t: list[int] = []
    zero_ratio_values: list[Fraction] = []
    repeated_potential_hits = 0
    potential_h = phi_h * (1 - total_gamma)

    for t in range(1, m):
        record = records[(i_h + t - 1) % m]
        local_gamma = record["Gamma"]
        local_h = record["H"]
        gamma = local_gamma * gamma
        source = local_gamma * source + local_h
        ratio = gamma / total_gamma
        b_t = total_gamma / gamma
        g_t = source - (1 - gamma) * phi_h
        if min_ratio is None or ratio < min_ratio:
            min_ratio = ratio
            min_ratio_t = t
        a_gt_p_hits += int(gamma > total_gamma)
        b_lt_one_hits += int(b_t < 1)
        positive_g_hits += int(g_t > 0)
        if g_t == 0:
            zero_g_t.append(t)
            zero_ratio_values.append(ratio)
            repeated_potential_hits += int(phi_values[(i_h + t) % m] * (1 - total_gamma) == potential_h)

    if min_ratio is None:
        min_ratio = Fraction(0)
    zero_period = period_gcd(zero_g_t)
    zero_ratio_unique_count = len(set(zero_ratio_values))
    return {
        "P": total_gamma,
        "log_P": math.log(float(total_gamma)),
        "proper_interval_count": m - 1,
        "a_gt_p_hits": a_gt_p_hits,
        "b_lt_one_hits": b_lt_one_hits,
        "min_A_over_P": min_ratio,
        "min_A_over_P_t": min_ratio_t,
        "positive_G_hits": positive_g_hits,
        "zero_G_count": len(zero_g_t),
        "zero_G_t": zero_g_t,
        "zero_G_period_gcd": zero_period,
        "zero_G_periodic": int(len(zero_g_t) >= 2 and zero_period > 0),
        "zero_A_over_P_unique_count": zero_ratio_unique_count,
        "zero_A_over_P_values": zero_ratio_values,
        "zero_repeated_potential_hits": repeated_potential_hits,
    }


def build_case_rows(
    *,
    case: tuple[int, int, int, int],
    h_values: tuple[int, ...],
) -> tuple[list[dict[str, object]], dict[str, object]]:
    n, u_defect, parent_p, parent_q = case
    defect = parent_q * n - parent_p * u_defect
    delta_param = defect_delta_parameter(defect=defect, parent_p=parent_p)
    if delta_param is None or delta_param <= 0:
        raise ValueError(f"row ({n},{u_defect}) is not a positive-defect same-cylinder row")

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
    c_counts: Counter[int] = Counter()
    for item in scratch:
        h = int(item["h"])
        q_h = (p + chi_rab - h) % n
        records = transition_skeleton(item["bits"])
        phase_to_index = {int(record["phase"]): index for index, record in enumerate(records)}
        i_h = phase_to_index[q_h]
        phi_values = tuple(item["values"][int(record["phase"])] + 5 for record in records)
        stats = multiplier_extremal_stats(records=records, phi_values=phi_values, i_h=i_h)
        c_min = len(records) - int(stats["min_A_over_P_t"])
        c_counts[c_min] += 1
        zero_ratio_text = ";".join(fraction_text(value) for value in stats["zero_A_over_P_values"])
        print(
            "  "
            f"h={h} m={len(records)} min_t={stats['min_A_over_P_t']} c={c_min} "
            f"A>P={stats['a_gt_p_hits']}/{stats['proper_interval_count']} "
            f"B<1={stats['b_lt_one_hits']}/{stats['proper_interval_count']} "
            f"minA/P≈{approx_text(stats['min_A_over_P'])} "
            f"zeroG={stats['zero_G_count']}",
            flush=True,
        )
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
                "local_bits_at_q_h": local_bits(item["bits"], q_h),
                "m": len(records),
                "i_h": i_h,
                "P": fraction_text(stats["P"]),
                "P_approx": approx_text(stats["P"]),
                "log_P_approx": f"{stats['log_P']:.12g}",
                "proper_interval_count": stats["proper_interval_count"],
                "A_t_gt_P_hits": stats["a_gt_p_hits"],
                "A_t_gt_P_all": int(stats["a_gt_p_hits"] == stats["proper_interval_count"]),
                "B_t_lt_1_hits": stats["b_lt_one_hits"],
                "B_t_lt_1_all": int(stats["b_lt_one_hits"] == stats["proper_interval_count"]),
                "min_A_over_P": fraction_text(stats["min_A_over_P"]),
                "min_A_over_P_approx": approx_text(stats["min_A_over_P"]),
                "min_A_over_P_t": stats["min_A_over_P_t"],
                "min_A_over_P_complement_length": c_min,
                "positive_G_hits": stats["positive_G_hits"],
                "zero_G_count": stats["zero_G_count"],
                "zero_G_t": compact_ints(stats["zero_G_t"]),
                "zero_G_period_gcd": stats["zero_G_period_gcd"],
                "zero_G_periodic": stats["zero_G_periodic"],
                "zero_A_over_P_unique_count": stats["zero_A_over_P_unique_count"],
                "zero_A_over_P_values": zero_ratio_text,
                "zero_repeated_potential_hits": stats["zero_repeated_potential_hits"],
                "zero_repeated_potential_all": int(
                    stats["zero_G_count"] == stats["zero_repeated_potential_hits"]
                ),
            }
        )

    c_values = ",".join(f"{key}:{c_counts[key]}" for key in sorted(c_counts))
    aggregate = {
        "row": f"({n},{u_defect})",
        "parent": f"{parent_p}/{parent_q}",
        "sample_count": len(rows),
        "Chi_rab": chi_rab,
        "operational_chi": operational_chi,
        "common_AtoB_chi_count": common_chi_count,
        "A_t_gt_P_all_hits": sum(int(row["A_t_gt_P_all"]) for row in rows),
        "B_t_lt_1_all_hits": sum(int(row["B_t_lt_1_all"]) for row in rows),
        "zero_G_samples": sum(int(row["zero_G_count"] > 0) for row in rows),
        "zero_G_total": sum(int(row["zero_G_count"]) for row in rows),
        "zero_repeated_potential_all_hits": sum(int(row["zero_repeated_potential_all"]) for row in rows),
        "c_values_for_min_A_over_P": c_values,
        "min_A_over_P_min": min(row["min_A_over_P_approx"] for row in rows) if rows else "",
    }
    return rows, aggregate


def summary_markdown(
    rows: list[dict[str, object]],
    aggregate_rows: list[dict[str, object]],
    *,
    output_prefix: Path,
) -> str:
    lines = [
        "# Multiplier-Extremal Diagnostic",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        f"Aggregate: [{output_prefix.name}_aggregate.csv]({output_prefix.name}_aggregate.csv)",
        f"Log: [{output_prefix.name}.log]({output_prefix.name}.log)",
        "",
        f"- samples: `{len(rows)}`",
        f"- `A_t > P` all proper intervals: `{sum(int(row['A_t_gt_P_all']) for row in rows)}/{len(rows)}`",
        f"- `B_t < 1` all proper intervals: `{sum(int(row['B_t_lt_1_all']) for row in rows)}/{len(rows)}`",
        f"- samples with interior `G_t = 0`: `{sum(int(row['zero_G_count'] > 0) for row in rows)}/{len(rows)}`",
        "",
    ]
    for row in aggregate_rows:
        lines.append(
            "- "
            f"`{row['row']}` parent `{row['parent']}`: "
            f"`A_t>P` `{row['A_t_gt_P_all_hits']}/{row['sample_count']}`, "
            f"zero-G samples `{row['zero_G_samples']}/{row['sample_count']}`, "
            f"zero-G total `{row['zero_G_total']}`, "
            f"c-values `{row['c_values_for_min_A_over_P']}`"
        )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--max-h", type=int, default=8)
    parser.add_argument("--h-values", default="")
    parser.add_argument("--include-rows", default="")
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    include_rows = parse_row_filter(args.include_rows)
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(args.max_h + 1))
    rows: list[dict[str, object]] = []
    aggregate_rows: list[dict[str, object]] = []
    for case in parse_cases_spec(args.cases):
        if include_rows is not None and (case[0], case[1]) not in include_rows:
            continue
        print(f"building case={case[0]}:{case[1]} h_count={len(h_values)}", flush=True)
        case_rows, aggregate = build_case_rows(case=case, h_values=h_values)
        rows.extend(case_rows)
        aggregate_rows.append(aggregate)
        print(f"built case={case[0]}:{case[1]} samples={len(case_rows)}", flush=True)

    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    aggregate_csv = args.output_prefix.parent / f"{args.output_prefix.name}_aggregate.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(output_csv, rows)
    append_csv_rows(aggregate_csv, aggregate_rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows, aggregate_rows, output_prefix=args.output_prefix))
    print(f"rows_written={output_csv}", flush=True)
    print(f"aggregate_written={aggregate_csv}", flush=True)
    print(f"summary_written={output_md}", flush=True)


if __name__ == "__main__":
    main()
