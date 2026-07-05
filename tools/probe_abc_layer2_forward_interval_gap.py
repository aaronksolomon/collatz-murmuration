"""Forward-interval contraction-gap diagnostic for ABC Layer 2."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows, fraction_text
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values, parse_row_filter
from tools.probe_abc_layer2_p2_slack_difference import defect_delta_parameter
from tools.probe_abc_layer2_reflected_ab_boundary import (
    a_to_b_phases,
    fast_cycle_coordinate_vector,
    local_bits,
    modal_value,
)
from tools.probe_abc_layer2_run_cocycle_dominance import interval_map, sign_text, transition_skeleton
from tools.probe_abc_layer2_two_arc_green_frontier import parse_cases_spec, shifted_word

DEFAULT_CASES = "1997:1259:84:53"
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/forward_interval_gap_20260705")


def approx_text(value: Fraction) -> str:
    return f"{float(value):.12g}"


def run_pair_text(records: tuple[dict[str, object], ...], start: int, length: int, *, limit: int = 16) -> str:
    pairs = [
        f"B{records[(start + offset) % len(records)]['b_run']}"
        f"A{records[(start + offset) % len(records)]['a_run']}"
        for offset in range(length)
    ]
    if len(pairs) <= limit:
        return " ".join(pairs)
    return " ".join(pairs[:limit]) + f" ... count={len(pairs)}"


def choose_common_chi(
    *,
    p: int,
    h_values: tuple[int, ...],
    word: tuple[int, ...],
    values: tuple[Fraction, ...],
) -> tuple[int, int, int, list[dict[str, object]]]:
    n = len(word)
    scratch: list[dict[str, object]] = []
    common_chi: set[int] | None = None
    for h in h_values:
        shifted_bits = shifted_word(word, shift=(p + h) % n)
        ato_b = a_to_b_phases(shifted_bits)
        chi_set = {(phase - p + h) % n for phase in ato_b}
        common_chi = set(chi_set) if common_chi is None else common_chi & chi_set
        shifted_values = tuple(values[(phase + p + h) % n] for phase in range(n))
        min_value = min(shifted_values)
        r_delta = min(phase for phase, value in enumerate(shifted_values) if value == min_value)
        scratch.append(
            {
                "h": h,
                "bits": shifted_bits,
                "values": shifted_values,
                "rDelta": r_delta,
                "kappa_from_rDelta": (r_delta - p + h) % n,
            }
        )
    common_chi = common_chi or set()
    operational_chi = modal_value([int(row["kappa_from_rDelta"]) for row in scratch])
    chi_rab = operational_chi if operational_chi in common_chi else min(common_chi)
    return chi_rab, operational_chi, len(common_chi), scratch


def forward_interval_stats(
    *,
    records: tuple[dict[str, object], ...],
    phi_h: Fraction,
    i_h: int,
) -> dict[str, object]:
    gamma = Fraction(1)
    source = Fraction(0)
    negative_count = 0
    automatic_count = 0
    automatic_positive_count = 0
    min_gap: Fraction | None = None
    min_t = 0
    min_gamma = Fraction(1)
    min_source = Fraction(0)
    min_end_index = i_h
    min_run_pairs = ""

    for t in range(1, len(records)):
        record = records[(i_h + t - 1) % len(records)]
        local_gamma = record["Gamma"]
        local_h = record["H"]
        gamma = local_gamma * gamma
        source = local_gamma * source + local_h
        phi_gap = (gamma - 1) * phi_h + source
        if gamma >= 1:
            automatic_count += 1
            automatic_positive_count += int(phi_gap > 0)
            continue
        negative_count += 1
        gap = source - (1 - gamma) * phi_h
        if min_gap is None or gap < min_gap:
            min_gap = gap
            min_t = t
            min_gamma = gamma
            min_source = source
            min_end_index = (i_h + t) % len(records)
            min_run_pairs = run_pair_text(records, i_h, t)

    if min_gap is None:
        min_gap = Fraction(0)
    complement_length = 0 if min_t == 0 else len(records) - min_t
    complement_gamma, complement_source = (
        (Fraction(1), Fraction(0))
        if min_t == 0
        else interval_map(records, min_end_index, i_h)
    )
    total_gamma = complement_gamma * min_gamma
    total_source = complement_gamma * min_source + complement_source
    return {
        "negative_interval_count": negative_count,
        "automatic_interval_count": automatic_count,
        "automatic_positive_count": automatic_positive_count,
        "min_gap": min_gap,
        "min_t": min_t,
        "complement_length": complement_length,
        "min_gamma": min_gamma,
        "min_source": min_source,
        "min_end_index": min_end_index,
        "min_run_pairs": min_run_pairs,
        "complement_gamma": complement_gamma,
        "complement_source": complement_source,
        "complement_run_pairs": run_pair_text(records, min_end_index, complement_length, limit=1000),
        "total_gamma": total_gamma,
        "total_source": total_source,
        "L_t": math.log(float(min_gamma)),
        "min_gap_sign": sign_text(min_gap),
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
    for item in scratch:
        h = int(item["h"])
        q_h = (p + chi_rab - h) % n
        records = transition_skeleton(item["bits"])
        phase_to_index = {int(record["phase"]): index for index, record in enumerate(records)}
        i_h = phase_to_index[q_h]
        phi_h = item["values"][q_h] + 5
        stats = forward_interval_stats(records=records, phi_h=phi_h, i_h=i_h)
        print(
            "  "
            f"h={h} q_h={q_h} transitions={len(records)} "
            f"negative={stats['negative_interval_count']} "
            f"auto={stats['automatic_positive_count']}/{stats['automatic_interval_count']} "
            f"min_gap_sign={stats['min_gap_sign']} min_t={stats['min_t']} "
            f"c={stats['complement_length']} "
            f"min_gap≈{approx_text(stats['min_gap'])}",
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
                "run_transition_count": len(records),
                "i_h": i_h,
                "phi_h": fraction_text(phi_h),
                "phi_h_approx": approx_text(phi_h),
                "negative_interval_count": stats["negative_interval_count"],
                "automatic_interval_count": stats["automatic_interval_count"],
                "automatic_positive_count": stats["automatic_positive_count"],
                "automatic_all_positive": int(
                    stats["automatic_interval_count"] == stats["automatic_positive_count"]
                ),
                "min_gap": fraction_text(stats["min_gap"]),
                "min_gap_approx": approx_text(stats["min_gap"]),
                "min_gap_sign": stats["min_gap_sign"],
                "min_t": stats["min_t"],
                "complement_length": stats["complement_length"],
                "min_end_index": stats["min_end_index"],
                "min_Gamma_J": fraction_text(stats["min_gamma"]),
                "min_Gamma_J_approx": approx_text(stats["min_gamma"]),
                "min_Gamma_Jc": fraction_text(stats["complement_gamma"]),
                "min_Gamma_Jc_approx": approx_text(stats["complement_gamma"]),
                "min_H_J": fraction_text(stats["min_source"]),
                "min_H_J_approx": approx_text(stats["min_source"]),
                "min_S_t": fraction_text(stats["min_source"]),
                "min_S_t_approx": approx_text(stats["min_source"]),
                "min_H_Jc": fraction_text(stats["complement_source"]),
                "min_H_Jc_approx": approx_text(stats["complement_source"]),
                "P": fraction_text(stats["total_gamma"]),
                "P_approx": approx_text(stats["total_gamma"]),
                "L_t_approx": f"{stats['L_t']:.12g}",
                "min_interval_run_pairs": stats["min_run_pairs"],
                "complement_run_pairs": stats["complement_run_pairs"],
            }
        )

    c_counts = Counter(int(row["complement_length"]) for row in rows)
    c_values = ",".join(f"{key}:{c_counts[key]}" for key in sorted(c_counts))
    aggregate = {
        "row": f"({n},{u_defect})",
        "parent": f"{parent_p}/{parent_q}",
        "sample_count": len(rows),
        "Chi_rab": chi_rab,
        "operational_chi": operational_chi,
        "common_AtoB_chi_count": common_chi_count,
        "positive_min_gap_hits": sum(int(Fraction(str(row["min_gap"])) > 0) for row in rows),
        "automatic_all_positive_hits": sum(int(row["automatic_all_positive"]) for row in rows),
        "negative_intervals": sum(int(row["negative_interval_count"]) for row in rows),
        "automatic_intervals": sum(int(row["automatic_interval_count"]) for row in rows),
        "c_values": c_values,
        "c_min": min(c_counts) if c_counts else "",
        "c_max": max(c_counts) if c_counts else "",
        "always_m_minus_small_c": int(bool(c_counts) and max(c_counts) <= 16),
    }
    return rows, aggregate


def summary_markdown(
    rows: list[dict[str, object]],
    aggregate_rows: list[dict[str, object]],
    *,
    output_prefix: Path,
) -> str:
    min_gap_hits = sum(int(row["min_gap_sign"] == "+") for row in rows)
    auto_hits = sum(int(row["automatic_all_positive"]) for row in rows)
    lines = [
        "# Forward-Interval Gap Diagnostic",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        f"Aggregate: [{output_prefix.name}_aggregate.csv]({output_prefix.name}_aggregate.csv)",
        f"Log: [{output_prefix.name}.log]({output_prefix.name}.log)",
        "",
        f"- samples: `{len(rows)}`",
        f"- positive minimum contraction gap: `{min_gap_hits}/{len(rows)}`",
        f"- automatic intervals positive: `{auto_hits}/{len(rows)}`",
        "",
    ]
    for row in aggregate_rows:
        lines.append(
            "- "
            f"`{row['row']}`: Chi_rab `{row['Chi_rab']}`, "
            f"positive min gap `{row['positive_min_gap_hits']}/{row['sample_count']}`, "
            f"automatic positive `{row['automatic_all_positive_hits']}/{row['sample_count']}`, "
            f"negative intervals `{row['negative_intervals']}`, "
            f"automatic intervals `{row['automatic_intervals']}`, "
            f"c-values `{row['c_values']}`"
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
