"""Run-level reflected dominance diagnostic for ABC Layer 2."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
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
    block_context,
    fast_cycle_coordinate_vector,
    local_bits,
    modal_value,
)
from tools.probe_abc_layer2_two_arc_green_frontier import parse_cases_spec, shifted_word

DEFAULT_CASES = "1997:1259:84:53"
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/run_cocycle_dominance_20260704")


def approx_text(value: Fraction) -> str:
    return f"{float(value):.12g}"


def valley_phases(bits: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(index for index, bit in enumerate(bits) if bits[index - 1] == 0 and bit == 1)


def outgoing_block(bits: tuple[int, ...], phase: int) -> str:
    n = len(bits)
    run = 0
    while run < n and bits[(phase + run) % n] == 1:
        run += 1
    if run == 1 and bits[(phase + 1) % n] == 0:
        return "A"
    if run == 2 and bits[(phase + 2) % n] == 0:
        return "B"
    return f"run{run}"


def transition_skeleton(bits: tuple[int, ...]) -> tuple[dict[str, object], ...]:
    valleys = valley_phases(bits)
    blocks = tuple(outgoing_block(bits, phase) for phase in valleys)
    records: list[dict[str, object]] = []
    for index, phase in enumerate(valleys):
        if block_context(bits, phase)[2] != "A->B":
            continue
        pos = index
        b_run = 0
        while blocks[pos % len(blocks)] == "B":
            b_run += 1
            pos += 1
        a_run = 0
        while blocks[pos % len(blocks)] == "A":
            a_run += 1
            pos += 1
        gamma = (Fraction(3, 4) ** a_run) * (Fraction(9, 8) ** b_run)
        h_term = 6 * (1 - (Fraction(3, 4) ** a_run))
        records.append(
            {
                "phase": phase,
                "valley_index": index,
                "b_run": b_run,
                "a_run": a_run,
                "Gamma": gamma,
                "H": h_term,
            }
        )
    return tuple(records)


def interval_map(records: tuple[dict[str, object], ...], start: int, stop: int) -> tuple[Fraction, Fraction]:
    gamma = Fraction(1)
    h_term = Fraction(0)
    count = (stop - start) % len(records)
    for step in range(count):
        item = records[(start + step) % len(records)]
        local_gamma = item["Gamma"]
        local_h = item["H"]
        gamma = local_gamma * gamma
        h_term = local_gamma * h_term + local_h
    return gamma, h_term


def sign_text(value: Fraction) -> str:
    if value > 0:
        return "+"
    if value < 0:
        return "-"
    return "0"


def compact_ints(values: set[int] | tuple[int, ...], *, limit: int = 16) -> str:
    ordered = tuple(sorted(values))
    if len(ordered) <= limit:
        return ",".join(str(value) for value in ordered)
    return ",".join(str(value) for value in ordered[:limit]) + f",...;count={len(ordered)}"


def build_case_rows(
    *,
    case: tuple[int, int, int, int],
    h_values: tuple[int, ...],
) -> tuple[list[dict[str, object]], list[dict[str, object]], dict[str, object]]:
    n, u_defect, parent_p, parent_q = case
    defect = parent_q * n - parent_p * u_defect
    delta_param = defect_delta_parameter(defect=defect, parent_p=parent_p)
    if delta_param is None or delta_param <= 0:
        raise ValueError(f"row ({n},{u_defect}) is not a positive-defect same-cylinder row")

    p = parent_p + 2
    word = uniform_ab_parity_vector(n, u_defect)
    values = fast_cycle_coordinate_vector(word)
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

    operational_chi = modal_value([int(row["kappa_from_rDelta"]) for row in scratch])
    common_chi = common_chi or set()
    chi_rab = operational_chi if operational_chi in common_chi else min(common_chi)

    sample_rows: list[dict[str, object]] = []
    competitor_rows: list[dict[str, object]] = []
    local_sign_counts: Counter[str] = Counter()
    for item in scratch:
        h = int(item["h"])
        q_h = (p + chi_rab - h) % n
        records = transition_skeleton(item["bits"])
        phase_to_index = {int(record["phase"]): index for index, record in enumerate(records)}
        i_h = phase_to_index[q_h]
        phi_values = tuple(item["values"][int(record["phase"])] + 5 for record in records)
        phi_h = phi_values[i_h]
        min_phi = min(phi_values)
        min_indices = tuple(index for index, value in enumerate(phi_values) if value == min_phi)
        diffs = tuple(phi_values[(index + 1) % len(phi_values)] - phi_values[index] for index in range(len(records)))
        for diff in diffs:
            local_sign_counts[sign_text(diff)] += 1
        lambda_hits = 0
        contraction_pairs = 0
        theta_hits = 0
        for index, record in enumerate(records):
            gamma_j, h_j = interval_map(records, i_h, index)
            gamma_jc, h_jc = interval_map(records, index, i_h)
            lambda_value = (1 - gamma_jc) * h_j - (1 - gamma_j) * h_jc
            profile_gap = phi_values[index] - phi_h
            lambda_hits += int((lambda_value > 0) == (profile_gap > 0) and (lambda_value == 0) == (profile_gap == 0))
            both_contract = gamma_j < 1 and gamma_jc < 1
            theta_j = "" if not both_contract else h_j / (1 - gamma_j)
            theta_jc = "" if not both_contract else h_jc / (1 - gamma_jc)
            if both_contract:
                contraction_pairs += 1
                theta_hits += int(theta_j >= theta_jc)
            competitor_rows.append(
                {
                    "n": n,
                    "u": u_defect,
                    "h": h,
                    "Chi_rab": chi_rab,
                    "q_h": q_h,
                    "i_h": i_h,
                    "i": index,
                    "q_i": record["phase"],
                    "b_i": record["b_run"],
                    "a_i": record["a_run"],
                    "Gamma_i": fraction_text(record["Gamma"]),
                    "H_i": fraction_text(record["H"]),
                    "phi_i": fraction_text(phi_values[index]),
                    "phi_gap": fraction_text(profile_gap),
                    "Gamma_J": fraction_text(gamma_j),
                    "Gamma_Jc": fraction_text(gamma_jc),
                    "H_J": fraction_text(h_j),
                    "H_Jc": fraction_text(h_jc),
                    "Lambda_rab_phi": fraction_text(lambda_value),
                    "lambda_sign_matches_phi_gap": int(
                        (lambda_value > 0) == (profile_gap > 0)
                        and (lambda_value == 0) == (profile_gap == 0)
                    ),
                    "both_intervals_contract": int(both_contract),
                    "Theta_J": "" if theta_j == "" else fraction_text(theta_j),
                    "Theta_Jc": "" if theta_jc == "" else fraction_text(theta_jc),
                    "theta_dominance": "" if not both_contract else int(theta_j >= theta_jc),
                }
            )
        sample_rows.append(
            {
                "n": n,
                "u": u_defect,
                "parent_P": parent_p,
                "parent_Q": parent_q,
                "h": h,
                "p": p,
                "Chi_rab": chi_rab,
                "operational_chi": operational_chi,
                "operational_chi_in_common_AtoB": int(operational_chi in common_chi),
                "common_AtoB_chi_count": len(common_chi),
                "q_h": q_h,
                "local_bits_at_q_h": local_bits(item["bits"], q_h),
                "run_transition_count": len(records),
                "i_h": i_h,
                "phi_h": fraction_text(phi_h),
                "min_phi": fraction_text(min_phi),
                "phi_h_is_min": int(phi_h == min_phi),
                "phi_h_is_unique_min": int(min_indices == (i_h,)),
                "local_min_indices": compact_ints(min_indices),
                "lambda_sign_matches": lambda_hits,
                "competitor_count": len(records),
                "contracting_pair_count": contraction_pairs,
                "theta_dominance_hits": theta_hits,
                "positive_step_count": sum(1 for diff in diffs if diff > 0),
                "negative_step_count": sum(1 for diff in diffs if diff < 0),
                "zero_step_count": sum(1 for diff in diffs if diff == 0),
            }
        )
    aggregate = {
        "row": f"({n},{u_defect})",
        "parent": f"{parent_p}/{parent_q}",
        "sample_count": len(sample_rows),
        "Chi_rab": chi_rab,
        "operational_chi": operational_chi,
        "common_AtoB_chi_count": len(common_chi),
        "phi_h_min_hits": sum(int(row["phi_h_is_min"]) for row in sample_rows),
        "phi_h_unique_min_hits": sum(int(row["phi_h_is_unique_min"]) for row in sample_rows),
        "lambda_sign_match_hits": sum(int(row["lambda_sign_matches"]) for row in sample_rows),
        "competitor_rows": sum(int(row["competitor_count"]) for row in sample_rows),
        "local_step_sign_counts": dict(local_sign_counts),
    }
    return sample_rows, competitor_rows, aggregate


def summary_markdown(
    rows: list[dict[str, object]],
    aggregate_rows: list[dict[str, object]],
    *,
    output_prefix: Path,
) -> str:
    total_competitors = sum(int(row["competitor_count"]) for row in rows)
    lambda_hits = sum(int(row["lambda_sign_matches"]) for row in rows)
    min_hits = sum(int(row["phi_h_is_min"]) for row in rows)
    unique_hits = sum(int(row["phi_h_is_unique_min"]) for row in rows)
    lines = [
        "# Run-Cocycle Dominance Diagnostic",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        f"Competitors: [{output_prefix.name}_competitors.csv]({output_prefix.name}_competitors.csv)",
        f"Aggregate: [{output_prefix.name}_aggregate.csv]({output_prefix.name}_aggregate.csv)",
        "",
        f"- samples: `{len(rows)}`",
        f"- `phi_h` is a minimum: `{min_hits}/{len(rows)}`",
        f"- `phi_h` is a unique minimum: `{unique_hits}/{len(rows)}`",
        f"- Lambda sign matches phi gap: `{lambda_hits}/{total_competitors}`",
        "",
    ]
    for row in aggregate_rows:
        lines.append(
            "- "
            f"`{row['row']}`: Chi_rab `{row['Chi_rab']}`, "
            f"unique min `{row['phi_h_unique_min_hits']}/{row['sample_count']}`, "
            f"lambda `{row['lambda_sign_match_hits']}/{row['competitor_rows']}`"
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
    competitor_rows: list[dict[str, object]] = []
    aggregate_rows: list[dict[str, object]] = []
    for case in parse_cases_spec(args.cases):
        if include_rows is not None and (case[0], case[1]) not in include_rows:
            continue
        print(f"building case={case[0]}:{case[1]}", flush=True)
        case_rows, case_competitors, aggregate = build_case_rows(case=case, h_values=h_values)
        rows.extend(case_rows)
        competitor_rows.extend(case_competitors)
        aggregate_rows.append(aggregate)
        print(
            f"built case={case[0]}:{case[1]} samples={len(case_rows)} competitors={len(case_competitors)}",
            flush=True,
        )
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    competitor_csv = args.output_prefix.parent / f"{args.output_prefix.name}_competitors.csv"
    aggregate_csv = args.output_prefix.parent / f"{args.output_prefix.name}_aggregate.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(output_csv, rows)
    append_csv_rows(competitor_csv, competitor_rows)
    append_csv_rows(aggregate_csv, aggregate_rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows, aggregate_rows, output_prefix=args.output_prefix))
    print(f"rows_written={output_csv}")
    print(f"competitors_written={competitor_csv}")
    print(f"aggregate_written={aggregate_csv}")
    print(f"summary_written={output_md}")


if __name__ == "__main__":
    main()
