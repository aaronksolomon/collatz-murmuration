"""Bridge L2-F24 run products to L2-F8/F9 transport products."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_abc_layer2_corrected_green_witness import choose_nearest_phase
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values
from tools.probe_abc_layer2_p2_slack_difference import defect_delta_parameter
from tools.probe_abc_layer2_reflected_ab_boundary import (
    a_to_b_phases,
    fast_cycle_coordinate_vector,
    local_bits,
    modal_value,
)
from tools.probe_abc_layer2_run_cocycle_dominance import transition_skeleton
from tools.probe_abc_layer2_two_arc_green_frontier import (
    build_row_static,
    interval_product,
    parse_cases_spec,
    prefix_ones,
    shifted_word,
    transport_to_target,
)

DEFAULT_CASES = (
    "149:93:84:53,485:305:84:53,1997:1259:84:53,"
    "3929:2477:84:53,7205:4545:84:53,"
    "1539:970:1054:665,4701:2965:1054:665"
)
DEFAULT_H_VALUES = "0,1,2,3,4,5,6,7,8"
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/transport_orientation_bridge_20260706")


def fraction_text(value: Fraction | str) -> str:
    if isinstance(value, str):
        return value
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def approx_text(value: Fraction | str) -> str:
    if isinstance(value, str):
        return ""
    return f"{float(value):.12g}"


def sign_text(value: Fraction) -> str:
    if value > 0:
        return "+"
    if value < 0:
        return "-"
    return "0"


def write_rows(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("")
        return
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def run_product(records: tuple[dict[str, object], ...], start: int, stop: int) -> Fraction:
    product = Fraction(1, 1)
    count = (stop - start) % len(records)
    for step in range(count):
        product *= records[(start + step) % len(records)]["Gamma"]
    return product


def next_record_index(phases: tuple[int, ...], phase: int, n: int) -> int:
    return min(range(len(phases)), key=lambda idx: ((phases[idx] - phase) % n, idx))


def previous_record_index(phases: tuple[int, ...], phase: int, n: int) -> int:
    return min(range(len(phases)), key=lambda idx: ((phase - phases[idx]) % n, idx))


def build_case_rows(case: tuple[int, int, int, int], h_values: tuple[int, ...]) -> list[dict[str, object]]:
    n, u_defect, parent_p, parent_q = case
    defect = parent_q * n - parent_p * u_defect
    delta_param = defect_delta_parameter(defect=defect, parent_p=parent_p)
    if delta_param is None or delta_param <= 0:
        raise ValueError(f"row ({n},{u_defect}) is not a positive-defect same-cylinder row")

    u_baseline = u_defect + delta_param
    p = parent_p + 2
    defect_word = uniform_ab_parity_vector(n, u_defect)
    defect_values = fast_cycle_coordinate_vector(defect_word)
    defect_static = build_row_static(n, u_defect)

    scratch: list[dict[str, object]] = []
    common_chi: set[int] | None = None
    for h in h_values:
        b = (p + h) % n
        bits = shifted_word(defect_word, shift=b)
        ato_b = a_to_b_phases(bits)
        chi_set = {(phase - p + h) % n for phase in ato_b}
        common_chi = set(chi_set) if common_chi is None else common_chi & chi_set
        shifted_values = tuple(defect_values[(phase + b) % n] for phase in range(n))
        min_value = min(shifted_values)
        r_delta = min(phase for phase, value in enumerate(shifted_values) if value == min_value)
        scratch.append(
            {
                "h": h,
                "b": b,
                "bits": bits,
                "rDelta": r_delta,
                "kappa_from_rDelta": (r_delta - p + h) % n,
            }
        )

    operational_chi = modal_value([int(row["kappa_from_rDelta"]) for row in scratch])
    common_chi = common_chi or set()
    chi_rab = operational_chi if operational_chi in common_chi else min(common_chi)

    rows: list[dict[str, object]] = []
    for item in scratch:
        h = int(item["h"])
        b = int(item["b"])
        bits = item["bits"]
        assert isinstance(bits, tuple)
        prefix = prefix_ones(bits)
        records = transition_skeleton(bits)
        phases = tuple(int(record["phase"]) for record in records)
        phase_to_index = {phase: index for index, phase in enumerate(phases)}
        q_h = (p + chi_rab - h) % n
        r_delta = int(item["rDelta"])
        s_h = q_h

        if q_h not in phase_to_index:
            relation_class = "q_h_not_AtoB"
            i_h = ""
            t_next = ""
            r_p_to_sh = interval_product(prefix, n=n, start=p, stop=s_h)
            rows.append(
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
                    "s_h": s_h,
                    "q_h": q_h,
                    "rDelta": r_delta,
                    "q_h_eq_rDelta": int(q_h == r_delta),
                    "i_h": i_h,
                    "p_is_AtoB": int(p in phase_to_index),
                    "relation_class": relation_class,
                    "t_from_i_h_to_next_p_cut": t_next,
                    "R_p_to_s_h": fraction_text(r_p_to_sh),
                    "R_p_to_s_h_approx": approx_text(r_p_to_sh),
                    "run_factor": "",
                    "local_correction": "",
                    "product_residual": "",
                    "R_p_to_s_h_lt_1": int(r_p_to_sh < 1),
                    "complement_lt_1": "",
                    "B_h_leading_relation": "unresolved",
                    "local_bits_at_s_h": local_bits(bits, q_h, radius=2),
                    "local_bits_at_p": local_bits(bits, p, radius=2),
                }
            )
            continue

        i_h = phase_to_index[q_h]
        p_is_atob = p in phase_to_index
        if p_is_atob:
            p_cut_index = phase_to_index[p]
            correction_start = p
            relation_class = "direct_AtoB_anchor"
        else:
            p_cut_index = next_record_index(phases, p, n)
            correction_start = phases[p_cut_index]
            relation_class = "next_AtoB_local_correction"

        r_p_to_sh = interval_product(prefix, n=n, start=p, stop=s_h)
        correction = interval_product(prefix, n=n, start=p, stop=correction_start)
        run_factor = run_product(records, p_cut_index, i_h)
        residual = r_p_to_sh / (correction * run_factor)

        # Relative to the L2-F24 root i_h, this is the complementary product
        # B_t for t from i_h to the p-side cut.
        t_from_ih_to_p_cut = (p_cut_index - i_h) % len(records)
        a_t = run_product(records, i_h, p_cut_index)
        b_t = run_product(records, p_cut_index, i_h)
        full_cycle = a_t * b_t
        complement_lt_1 = int(b_t < 1)

        rows.append(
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
                "s_h": s_h,
                "q_h": q_h,
                "rDelta": r_delta,
                "q_h_eq_rDelta": int(q_h == r_delta),
                "i_h": i_h,
                "m": len(records),
                "p_is_AtoB": int(p_is_atob),
                "p_cut_phase": correction_start,
                "p_cut_index": p_cut_index,
                "relation_class": relation_class,
                "t_from_i_h_to_next_p_cut": t_from_ih_to_p_cut,
                "R_p_to_s_h": fraction_text(r_p_to_sh),
                "R_p_to_s_h_approx": approx_text(r_p_to_sh),
                "run_factor": fraction_text(run_factor),
                "run_factor_approx": approx_text(run_factor),
                "local_correction": fraction_text(correction),
                "local_correction_approx": approx_text(correction),
                "product_residual": fraction_text(residual),
                "product_residual_eq_1": int(residual == 1),
                "R_p_to_s_h_lt_1": int(r_p_to_sh < 1),
                "run_factor_lt_1": int(run_factor < 1),
                "complement_lt_1": complement_lt_1,
                "A_t_i_h_to_p_cut": fraction_text(a_t),
                "B_t_p_cut_to_i_h": fraction_text(b_t),
                "P_cyc": fraction_text(full_cycle),
                "B_h_leading_relation": "R_p_to_s_h=local_correction*B_t",
                "local_bits_at_s_h": local_bits(bits, q_h, radius=2),
                "local_bits_at_p": local_bits(bits, p, radius=2),
                "local_bits_at_p_cut": local_bits(bits, correction_start, radius=2),
            }
        )

    return rows


def summary_markdown(rows: list[dict[str, object]], output_prefix: Path) -> str:
    relation_counts = Counter(str(row["relation_class"]) for row in rows)
    residual_ok = sum(int(row.get("product_residual_eq_1", 0)) for row in rows)
    qh_eq_rdelta = sum(int(row["q_h_eq_rDelta"]) for row in rows)
    upper = sum(int(row["R_p_to_s_h_lt_1"]) for row in rows)
    complement = sum(int(row["complement_lt_1"]) for row in rows if row["complement_lt_1"] != "")
    resolved = sum(1 for row in rows if row["B_h_leading_relation"] != "unresolved")
    lines = [
        "# Transport Orientation Bridge Probe",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        f"Summary: [{output_prefix.name}_summary.md]({output_prefix.name}_summary.md)",
        f"Log: [{output_prefix.name}.log]({output_prefix.name}.log)",
        "",
        "This probe compares the bit-level transport product",
        "$R^\\Delta_{p\\to s_h}$ with the run-skeleton products from L2-F24.",
        "",
        f"- samples: `{len(rows)}`",
        f"- resolved product identities: `{residual_ok}/{resolved}`",
        f"- q_h equals defect minimizer rDelta: `{qh_eq_rdelta}/{len(rows)}`",
        f"- R_p_to_s_h < 1: `{upper}/{len(rows)}`",
        f"- complementary run factor < 1: `{complement}/{resolved}`",
        f"- relation classes: `{dict(sorted(relation_counts.items()))}`",
        "",
        "## Interpretation",
        "",
        "When the anchor phase $p$ is not itself an `A -> B` run-skeleton cut,",
        "the leading transport factor decomposes as",
        "",
        "```math",
        "R^\\Delta_{p\\to s_h}",
        "=",
        "R^\\Delta_{p\\to p^+}\\,B_t,",
        "```",
        "",
        "where $p^+$ is the next `A -> B` cut and $B_t$ is the L2-F24",
        "complementary product from $p^+$ back to the reflected cut $i_h$.",
        "Thus the requested orientation is the complementary product direction,",
        "with an explicit local correction from $p$ to $p^+$.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--h-values", default=DEFAULT_H_VALUES)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    args = parser.parse_args()

    h_values = parse_h_values(args.h_values)
    if h_values is None:
        raise ValueError("--h-values must be explicit for this probe")

    all_rows: list[dict[str, object]] = []
    cases = parse_cases_spec(args.cases)
    total = len(cases)
    print(f"[start] cases={total} h_values={h_values}", flush=True)
    for index, case in enumerate(cases, start=1):
        rows = build_case_rows(case, h_values)
        all_rows.extend(rows)
        failures = sum(1 for row in rows if int(row.get("product_residual_eq_1", 0)) != 1)
        print(
            f"[case] {index}/{total} row=({case[0]},{case[1]}) "
            f"samples={len(rows)} product_failures={failures}",
            flush=True,
        )

    rows_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    write_rows(rows_csv, all_rows)
    summary_md.write_text(summary_markdown(all_rows, args.output_prefix))
    print(f"[done] rows={rows_csv}", flush=True)
    print(f"[done] summary={summary_md}", flush=True)


if __name__ == "__main__":
    main()
