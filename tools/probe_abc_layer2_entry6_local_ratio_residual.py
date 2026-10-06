"""Entry 6 local-ratio residual support probe for ABC Layer 2.

This is a run-pair diagnostic.  It compares the determinant-one same-n
baseline row with a positive-defect row after the standard parent-anchor
shift and records the local residual

    Omega_k = Gamma_k^Delta Y_{k-1}^0 - Y_k^0.

The defect row supplies the run-skeleton cuts.  The baseline multiplier is
computed over the same adjacent defect cuts, so the displayed identity is a
direct interval recurrence check rather than a same-phase transition match.
"""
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
from tools.probe_abc_layer2_forward_interval_gap import choose_common_chi
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values, parse_row_filter
from tools.probe_abc_layer2_p2_slack_difference import defect_delta_parameter
from tools.probe_abc_layer2_reflected_ab_boundary import fast_cycle_coordinate_vector, local_bits
from tools.probe_abc_layer2_run_cocycle_dominance import sign_text, transition_skeleton
from tools.probe_abc_layer2_two_arc_green_frontier import (
    in_forward_open_closed,
    interval_ones,
    interval_product,
    parse_cases_spec,
    prefix_ones,
    shifted_word,
)

DEFAULT_CASES = "149:93:84:53,485:305:84:53,1997:1259:84:53"
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/entry6_local_ratio_residual_small_20260706")


def log_int(value: int) -> float:
    if value <= 0:
        raise ValueError("log_int expects a positive integer")
    bit_length = value.bit_length()
    if bit_length <= 900:
        return math.log(float(value))
    shift = bit_length - 53
    return math.log(float(value >> shift)) + shift * math.log(2)


def log_fraction(value: Fraction) -> float:
    if value <= 0:
        raise ValueError("log_fraction expects a positive rational")
    return log_int(value.numerator) - log_int(value.denominator)


def approx_text(value: Fraction) -> str:
    if value == 0:
        return "0"
    sign = "-" if value < 0 else ""
    abs_value = abs(value)
    log_abs = log_fraction(abs_value)
    if -700 < log_abs < 700:
        return f"{float(value):.12g}"
    log10_abs = log_abs / math.log(10)
    exponent = math.floor(log10_abs)
    mantissa = math.exp((log10_abs - exponent) * math.log(10))
    return f"{sign}{mantissa:.12g}e{exponent}"


def cyclic_window(bits: tuple[int, ...], phase: int, *, radius: int = 5) -> str:
    n = len(bits)
    return "".join(str(bits[(phase + offset) % n]) for offset in range(-radius, radius + 1))


def role_from_d(d_value: int | None) -> str:
    if d_value is None or d_value == 0:
        return "none"
    if d_value > 0:
        return "insert"
    return "remove"


def run_product(
    records: tuple[dict[str, object], ...],
    *,
    start_index: int,
    stop_index: int,
) -> Fraction:
    product = Fraction(1)
    count = (stop_index - start_index) % len(records)
    for offset in range(count):
        product *= records[(start_index + offset) % len(records)]["Gamma"]
    return product


def run_block_rows(
    rows: list[dict[str, object]],
    *,
    n: int,
    u_defect: int,
    parent_p: int,
    parent_q: int,
    baseline_u: int,
    delta_param: int,
    h: int,
    q_h: int,
) -> list[dict[str, object]]:
    blocks: list[dict[str, object]] = []
    active: list[dict[str, object]] = []
    block_index = 0

    def flush_active() -> None:
        nonlocal block_index, active
        if not active:
            return
        arc_labels = Counter(str(row["arc_label"]) for row in active)
        role_counts = Counter(str(row["exchange_role"]) for row in active)
        sum_u2_insert = sum(
            (Fraction(str(row["U_2"])) for row in active if row["exchange_role"] == "insert"),
            Fraction(0),
        )
        sum_u2_remove = sum(
            (Fraction(str(row["U_2"])) for row in active if row["exchange_role"] == "remove"),
            Fraction(0),
        )
        sum_uh_insert = sum(
            (Fraction(str(row["U_h"])) for row in active if row["exchange_role"] == "insert"),
            Fraction(0),
        )
        sum_uh_remove = sum(
            (Fraction(str(row["U_h"])) for row in active if row["exchange_role"] == "remove"),
            Fraction(0),
        )
        sum_omega = sum((Fraction(str(row["Omega_k"])) for row in active), Fraction(0))
        sum_log = sum(float(row["log_ratio_k_approx"]) for row in active)
        blocks.append(
            {
                "n": n,
                "u": u_defect,
                "baseline_u": baseline_u,
                "parent_P": parent_p,
                "parent_Q": parent_q,
                "Delta": delta_param,
                "h": h,
                "q_h": q_h,
                "block_index": block_index,
                "block_len": len(active),
                "start_run_index": active[0]["run_index"],
                "end_run_index": active[-1]["run_index"],
                "start_phase": active[0]["phase"],
                "end_phase": active[-1]["phase"],
                "arc_labels": ",".join(f"{key}:{arc_labels[key]}" for key in sorted(arc_labels)),
                "insert_count": role_counts["insert"],
                "remove_count": role_counts["remove"],
                "none_count": role_counts["none"],
                "sum_log_ratio_approx": f"{sum_log:.12g}",
                "sum_Omega": fraction_text(sum_omega),
                "sum_Omega_approx": approx_text(sum_omega),
                "sum_U2_insert": fraction_text(sum_u2_insert),
                "sum_U2_remove": fraction_text(sum_u2_remove),
                "sum_U2_insert_minus_remove": fraction_text(sum_u2_insert - sum_u2_remove),
                "U2_block_majorization": int(sum_u2_insert >= sum_u2_remove),
                "sum_Uh_insert": fraction_text(sum_uh_insert),
                "sum_Uh_remove": fraction_text(sum_uh_remove),
                "sum_Uh_insert_minus_remove": fraction_text(sum_uh_insert - sum_uh_remove),
                "Uh_block_majorization": int(sum_uh_insert >= sum_uh_remove),
            }
        )
        block_index += 1
        active = []

    for row in rows:
        if float(row["log_ratio_k_approx"]) > 0:
            active.append(row)
        else:
            flush_active()
    flush_active()
    return blocks


def build_case_rows(
    *,
    case: tuple[int, int, int, int],
    h_values: tuple[int, ...],
) -> tuple[list[dict[str, object]], list[dict[str, object]], list[dict[str, object]]]:
    n, u_defect, parent_p, parent_q = case
    defect = parent_q * n - parent_p * u_defect
    delta_param = defect_delta_parameter(defect=defect, parent_p=parent_p)
    if delta_param is None or delta_param <= 0:
        raise ValueError(f"row ({n},{u_defect}) is not a positive-defect same-cylinder row")
    u_baseline = u_defect + delta_param
    baseline_defect = parent_q * n - parent_p * u_baseline
    if baseline_defect != 1:
        raise ValueError(f"same-n baseline for ({n},{u_defect}) is not determinant one")

    p = parent_p + 2
    baseline_word = uniform_ab_parity_vector(n, u_baseline)
    defect_word = uniform_ab_parity_vector(n, u_defect)
    baseline_values = fast_cycle_coordinate_vector(baseline_word)
    defect_values = fast_cycle_coordinate_vector(defect_word)
    chi_rab, operational_chi, common_chi_count, scratch = choose_common_chi(
        p=p,
        h_values=h_values,
        word=defect_word,
        values=defect_values,
    )

    all_rows: list[dict[str, object]] = []
    block_rows: list[dict[str, object]] = []
    aggregate_rows: list[dict[str, object]] = []
    scratch_by_h = {int(item["h"]): item for item in scratch}

    for h in h_values:
        item = scratch_by_h[h]
        b = (p + h) % n
        baseline_bits = shifted_word(baseline_word, shift=b)
        defect_bits = item["bits"]
        defect_prefix = prefix_ones(defect_bits)
        baseline_prefix = prefix_ones(baseline_bits)
        shifted_baseline_values = tuple(baseline_values[(phase + b) % n] for phase in range(n))
        records_delta = transition_skeleton(defect_bits)
        phase_to_delta_index = {int(record["phase"]): index for index, record in enumerate(records_delta)}
        q_h = (p + chi_rab - h) % n
        i_h = phase_to_delta_index[q_h]
        index_two = min(
            range(len(records_delta)),
            key=lambda index: ((int(records_delta[index]["phase"]) - 2) % n),
        )

        print(
            "  "
            f"h={h} q_h={q_h} transitions_delta={len(records_delta)} "
            "baseline_on_same_cuts=1",
            flush=True,
        )

        h_rows: list[dict[str, object]] = []
        d_le_zero_count = 0
        d_le_zero_omega_negative = 0
        positive_log_count = 0
        identity_mismatch_count = 0

        for index, record_delta in enumerate(records_delta):
            phase = int(record_delta["phase"])
            prev_index = (index - 1) % len(records_delta)
            prev_phase = int(records_delta[prev_index]["phase"])
            step_delta = records_delta[prev_index]
            gamma_delta = step_delta["Gamma"]
            gamma0 = interval_product(baseline_prefix, n=n, start=prev_phase, stop=phase)
            baseline_interval_ones = interval_ones(baseline_prefix, n=n, start=prev_phase, stop=phase)
            baseline_interval_len = (phase - prev_phase) % n
            c_delta = int(step_delta["b_run"]) - 2
            c0 = baseline_interval_ones - 2
            d_value = c_delta - c0
            y_prev = shifted_baseline_values[prev_phase] + Fraction(1, 2)
            y0 = shifted_baseline_values[phase] + Fraction(1, 2)
            beta0 = y0 - gamma0 * y_prev
            omega = gamma_delta * y_prev - y0
            omega_from_identity = (gamma_delta - gamma0) * y_prev - beta0
            identity_mismatch_count += int(omega_from_identity != omega)
            ratio = gamma_delta * y_prev / y0
            log_ratio = log_fraction(ratio)
            u_2 = run_product(records_delta, start_index=index, stop_index=index_two) * y0
            u_h = run_product(records_delta, start_index=index, stop_index=i_h) * y0
            u_2_phase = interval_product(defect_prefix, n=n, start=phase, stop=2) * y0
            u_h_phase = interval_product(defect_prefix, n=n, start=phase, stop=q_h) * y0
            arc_label = "arc_2_to_h" if in_forward_open_closed(start=2, stop=q_h, phase=phase, n=n) else "arc_h_to_2"
            if d_value <= 0:
                d_le_zero_count += 1
                d_le_zero_omega_negative += int(omega < 0)
            positive_log_count += int(log_ratio > 0)
            h_rows.append(
                {
                    "n": n,
                    "u": u_defect,
                    "baseline_u": u_baseline,
                    "parent_P": parent_p,
                    "parent_Q": parent_q,
                    "Delta": delta_param,
                    "h": h,
                    "b": b,
                    "p": p,
                    "Chi_rab": chi_rab,
                    "operational_chi": operational_chi,
                    "common_AtoB_chi_count": common_chi_count,
                    "q_h": q_h,
                    "i_h": i_h,
                    "run_index": index,
                    "phase": phase,
                    "prev_run_index": prev_index,
                    "prev_phase": prev_phase,
                    "c_k_0": c0,
                    "c_k_Delta": c_delta,
                    "d_k": d_value,
                    "baseline_interval_len": baseline_interval_len,
                    "baseline_interval_ones": baseline_interval_ones,
                    "gamma0": fraction_text(gamma0),
                    "gammaDelta": fraction_text(gamma_delta),
                    "beta0": fraction_text(beta0),
                    "Y_prev_0": fraction_text(y_prev),
                    "Y0": fraction_text(y0),
                    "Omega_k": fraction_text(omega),
                    "Omega_identity": fraction_text(omega_from_identity),
                    "Omega_identity_matches": int(omega_from_identity == omega),
                    "Omega_k_approx": approx_text(omega),
                    "log_ratio_k_approx": f"{log_ratio:.12g}",
                    "U_2": fraction_text(u_2),
                    "U_2_approx": approx_text(u_2),
                    "U_h": fraction_text(u_h),
                    "U_h_approx": approx_text(u_h),
                    "U_2_phase": fraction_text(u_2_phase),
                    "U_2_phase_approx": approx_text(u_2_phase),
                    "U_h_phase": fraction_text(u_h_phase),
                    "U_h_phase_approx": approx_text(u_h_phase),
                    "arc_label": arc_label,
                    "exchange_role": role_from_d(d_value),
                    "baseline_transition_present": 1,
                    "local_bits_delta": local_bits(defect_bits, phase),
                    "window_delta": cyclic_window(defect_bits, phase),
                    "local_bits_baseline": local_bits(baseline_bits, phase),
                    "window_baseline": cyclic_window(baseline_bits, phase),
                    "d_le_zero_implies_omega_negative": ""
                    if d_value > 0
                    else int(omega < 0),
                }
            )

        all_rows.extend(h_rows)
        h_blocks = run_block_rows(
            h_rows,
            n=n,
            u_defect=u_defect,
            parent_p=parent_p,
            parent_q=parent_q,
            baseline_u=u_baseline,
            delta_param=delta_param,
            h=h,
            q_h=q_h,
        )
        block_rows.extend(h_blocks)
        uh_block_pass = sum(int(row["Uh_block_majorization"]) for row in h_blocks)
        u2_block_pass = sum(int(row["U2_block_majorization"]) for row in h_blocks)
        omega_values = [Fraction(str(row["Omega_k"])) for row in h_rows]
        log_values = [float(row["log_ratio_k_approx"]) for row in h_rows]
        aggregate_rows.append(
            {
                "n": n,
                "u": u_defect,
                "baseline_u": u_baseline,
                "parent_P": parent_p,
                "parent_Q": parent_q,
                "Delta": delta_param,
                "h": h,
                "p": p,
                "Chi_rab": chi_rab,
                "operational_chi": operational_chi,
                "common_AtoB_chi_count": common_chi_count,
                "q_h": q_h,
                "i_h": i_h,
                "run_transition_count": len(h_rows),
                "omega_identity_mismatch_count": identity_mismatch_count,
                "d_le_zero_count": d_le_zero_count,
                "d_le_zero_omega_negative": d_le_zero_omega_negative,
                "d_le_zero_rule_pass": int(d_le_zero_count == d_le_zero_omega_negative),
                "positive_log_ratio_count": positive_log_count,
                "residual_positive_block_count": len(h_blocks),
                "U2_block_majorization_passes": u2_block_pass,
                "Uh_block_majorization_passes": uh_block_pass,
                "all_U2_blocks_majorized": int(u2_block_pass == len(h_blocks)),
                "all_Uh_blocks_majorized": int(uh_block_pass == len(h_blocks)),
                "sum_Omega": fraction_text(sum(omega_values, Fraction(0))),
                "sum_Omega_approx": approx_text(sum(omega_values, Fraction(0))),
                "min_Omega_approx": approx_text(min(omega_values)),
                "max_Omega_approx": approx_text(max(omega_values)),
                "sum_log_ratio_approx": f"{sum(log_values):.12g}",
                "min_log_ratio_approx": f"{min(log_values):.12g}",
                "max_log_ratio_approx": f"{max(log_values):.12g}",
                "Omega_signs": ",".join(
                    f"{key}:{Counter(sign_text(value) for value in omega_values)[key]}"
                    for key in ("-", "0", "+")
                ),
            }
        )
        print(
            "  "
            f"h={h} positive_log={positive_log_count} "
            f"blocks={len(h_blocks)} d<=0 rule={d_le_zero_omega_negative}/{d_le_zero_count} "
            f"Uh_blocks={uh_block_pass}/{len(h_blocks)}",
            flush=True,
        )

    return all_rows, block_rows, aggregate_rows


def summary_markdown(
    rows: list[dict[str, object]],
    block_rows: list[dict[str, object]],
    aggregate_rows: list[dict[str, object]],
    *,
    output_prefix: Path,
) -> str:
    total_blocks = len(block_rows)
    d_rule_pass = sum(int(row["d_le_zero_rule_pass"]) for row in aggregate_rows)
    u2_all = sum(int(row["all_U2_blocks_majorized"]) for row in aggregate_rows)
    uh_all = sum(int(row["all_Uh_blocks_majorized"]) for row in aggregate_rows)
    identity_mismatches = sum(int(row["omega_identity_mismatch_count"]) for row in aggregate_rows)
    lines = [
        "# Entry 6 Local-Ratio Residual Probe",
        "",
        "Run-pair diagnostic for the local residual reduction in Entry 6.",
        "",
        f"- rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        f"- blocks: [{output_prefix.name}_blocks.csv]({output_prefix.name}_blocks.csv)",
        f"- aggregate: [{output_prefix.name}_aggregate.csv]({output_prefix.name}_aggregate.csv)",
        f"- log: [{output_prefix.name}.log]({output_prefix.name}.log)",
        "",
        "## Snapshot",
        "",
        f"- run rows: `{len(rows)}`",
        f"- residual-positive blocks: `{total_blocks}`",
        f"- exact residual identity mismatches: `{identity_mismatches}`",
        f"- `d_k <= 0 => Omega_k < 0`: `{d_rule_pass}/{len(aggregate_rows)}` row/h samples",
        f"- all `U_2` positive blocks majorized: `{u2_all}/{len(aggregate_rows)}` row/h samples",
        f"- all `U_h` positive blocks majorized: `{uh_all}/{len(aggregate_rows)}` row/h samples",
        "",
        "## Row/H Summary",
    ]
    for row in aggregate_rows:
        lines.append(
            "- "
            f"`({row['n']},{row['u']}) h={row['h']}`: "
            f"transitions `{row['run_transition_count']}`, "
            f"positive-log sites `{row['positive_log_ratio_count']}`, "
            f"blocks `{row['residual_positive_block_count']}`, "
            f"`d<=0` rule `{row['d_le_zero_omega_negative']}/{row['d_le_zero_count']}`, "
            f"`U_h` blocks `{row['Uh_block_majorization_passes']}/"
            f"{row['residual_positive_block_count']}`"
        )
    lines.extend(
        [
            "",
            "## Notes",
            "",
            (
                "- Baseline multipliers are computed on the same adjacent defect cuts; "
                "this is a same-cut recurrence diagnostic."
            ),
            (
                "- Under this same-cut convention, `d_k` is an interval count contrast, "
                "not necessarily the pure collapsed-pair atom from the algebraic idealization."
            ),
            "- `U_2` and `U_h` are run-pair transports from the next run-pair cut to the target run-pair cut.",
            (
                "- `U_2_phase` and `U_h_phase` are also recorded as direct phase-level "
                "transports from the current cut to the target phase."
            ),
            "- `exchange_role` is the sign of the run-pair multiplier defect `d_k = c_k^Delta - c_k^0`.",
        ]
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
    block_rows: list[dict[str, object]] = []
    aggregate_rows: list[dict[str, object]] = []
    for case in parse_cases_spec(args.cases):
        if include_rows is not None and (case[0], case[1]) not in include_rows:
            continue
        print(f"building case={case[0]}:{case[1]} h_count={len(h_values)}", flush=True)
        case_rows, case_block_rows, case_aggregate_rows = build_case_rows(
            case=case,
            h_values=h_values,
        )
        rows.extend(case_rows)
        block_rows.extend(case_block_rows)
        aggregate_rows.extend(case_aggregate_rows)
        print(
            f"built case={case[0]}:{case[1]} run_rows={len(case_rows)} "
            f"blocks={len(case_block_rows)}",
            flush=True,
        )

    rows_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    blocks_csv = args.output_prefix.parent / f"{args.output_prefix.name}_blocks.csv"
    aggregate_csv = args.output_prefix.parent / f"{args.output_prefix.name}_aggregate.csv"
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(rows_csv, rows)
    append_csv_rows(blocks_csv, block_rows)
    append_csv_rows(aggregate_csv, aggregate_rows)
    summary_md.parent.mkdir(parents=True, exist_ok=True)
    summary_md.write_text(
        summary_markdown(
            rows,
            block_rows,
            aggregate_rows,
            output_prefix=args.output_prefix,
        )
    )
    print(f"rows_written={rows_csv}", flush=True)
    print(f"blocks_written={blocks_csv}", flush=True)
    print(f"aggregate_written={aggregate_csv}", flush=True)
    print(f"summary_written={summary_md}", flush=True)


if __name__ == "__main__":
    main()
