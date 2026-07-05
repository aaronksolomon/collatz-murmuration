"""Valley and AB-transition diagnostic for ABC Layer 2."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import affine_for_parity_vector, uniform_ab_parity_vector
from tools.probe_abc_layer2_corrected_green_witness import fraction_text
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values, parse_row_filter
from tools.probe_abc_layer2_p2_slack_difference import defect_delta_parameter
from tools.probe_abc_layer2_reflected_phase_audit import StreamingCsvWriter
from tools.probe_abc_layer2_two_arc_green_frontier import parse_cases_spec, shifted_word

DEFAULT_CASES = "1997:1259:84:53"
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/valley_transition_audit_20260704")


def approx_text(value: Fraction) -> str:
    return f"{float(value):.12g}"


def cyclic_distance(n: int, a: int, b: int) -> int:
    return min((a - b) % n, (b - a) % n)


def modal_value(values: list[int]) -> int:
    counts = Counter(values)
    return max(counts.items(), key=lambda item: (item[1], -item[0]))[0]


def valley_phases(bits: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(index for index, bit in enumerate(bits) if bits[index - 1] == 0 and bit == 1)


def outgoing_block(bits: tuple[int, ...], valley: int) -> str:
    n = len(bits)
    if bits[valley] != 1 or bits[valley - 1] != 0:
        raise ValueError("outgoing block must start at a 01 valley")
    one_run = 0
    while one_run < n and bits[(valley + one_run) % n] == 1:
        one_run += 1
    if one_run == 1 and bits[(valley + 1) % n] == 0:
        return "A"
    if one_run == 2 and bits[(valley + 2) % n] == 0:
        return "B"
    return f"run{one_run}"


def transition_type(blocks: tuple[str, ...], index: int) -> str:
    return f"{blocks[index - 1]}->{blocks[index]}"


def fast_cycle_coordinate_vector(bits: tuple[int, ...]) -> tuple[Fraction, ...]:
    values = [affine_for_parity_vector(bits).fixed_point()]
    for bit in bits[:-1]:
        if bit:
            values.append((3 * values[-1] + 1) / 2)
        else:
            values.append(values[-1] / 2)
    return tuple(values)


def build_case_rows(
    *,
    case: tuple[int, int, int, int],
    h_values: tuple[int, ...],
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    n, u_defect, parent_p, parent_q = case
    defect = parent_q * n - parent_p * u_defect
    delta_param = defect_delta_parameter(defect=defect, parent_p=parent_p)
    if delta_param is None or delta_param <= 0:
        raise ValueError(f"row ({n},{u_defect}) is not a positive-defect same-cylinder row")

    u_baseline = u_defect + delta_param
    baseline_word = uniform_ab_parity_vector(n, u_baseline)
    defect_word = uniform_ab_parity_vector(n, u_defect)
    baseline_fixed_points = fast_cycle_coordinate_vector(baseline_word)
    defect_fixed_points = fast_cycle_coordinate_vector(defect_word)
    p = parent_p + 2

    scratch_rows: list[dict[str, object]] = []
    for h in h_values:
        b = (p + h) % n
        baseline_values = tuple(baseline_fixed_points[(phase + b) % n] for phase in range(n))
        defect_values = tuple(defect_fixed_points[(phase + b) % n] for phase in range(n))
        m_a_0 = min(baseline_values)
        min_phases_0 = tuple(phase for phase, value in enumerate(baseline_values) if value == m_a_0)
        m_a_delta = min(defect_values)
        min_phases_delta = tuple(phase for phase, value in enumerate(defect_values) if value == m_a_delta)
        r0 = min(min_phases_0, key=lambda phase: (cyclic_distance(n, phase, p), (phase - p) % n))
        r_delta = min(
            min_phases_delta,
            key=lambda phase: (cyclic_distance(n, phase, r0), (phase - r0) % n),
        )
        scratch_rows.append(
            {
                "h": h,
                "b": b,
                "r0": r0,
                "rDelta": r_delta,
                "defect_values": defect_values,
                "defect_bits": shifted_word(defect_word, shift=b),
                "kappa_from_rDelta": (r_delta - p + h) % n,
            }
        )

    kappa = modal_value([int(row["kappa_from_rDelta"]) for row in scratch_rows])
    rows: list[dict[str, object]] = []
    argmin_rows: list[dict[str, object]] = []
    for item in scratch_rows:
        h = int(item["h"])
        s_h = (p + kappa - h) % n
        bits = item["defect_bits"]
        values = item["defect_values"]
        valleys = valley_phases(bits)
        blocks = tuple(outgoing_block(bits, valley) for valley in valleys)
        valley_values = tuple(values[valley] for valley in valleys)
        min_y = min(valley_values)
        max_y = max(valley_values)
        all_y_gt_1 = all(value > 1 for value in valley_values)
        valley_index_by_phase = {phase: index for index, phase in enumerate(valleys)}
        reflected_valley_index = valley_index_by_phase.get(s_h)
        reflected_transition = (
            ""
            if reflected_valley_index is None
            else transition_type(blocks, reflected_valley_index)
        )
        argmin_indices = tuple(index for index, value in enumerate(valley_values) if value == min_y)
        argmin_transition_types = tuple(transition_type(blocks, index) for index in argmin_indices)
        non_ab_argmins = [
            index for index, transition in zip(argmin_indices, argmin_transition_types, strict=True)
            if transition != "A->B"
        ]

        rows.append(
            {
                "n": n,
                "u": u_defect,
                "baseline_u": u_baseline,
                "parent_P": parent_p,
                "parent_Q": parent_q,
                "Delta": delta_param,
                "h": h,
                "p": p,
                "b": item["b"],
                "kappa": kappa,
                "s_h": s_h,
                "rDelta": item["rDelta"],
                "reflected_ok": int(int(item["rDelta"]) == s_h),
                "valley_count": len(valleys),
                "min_y": fraction_text(min_y),
                "max_y": fraction_text(max_y),
                "min_y_approx": approx_text(min_y),
                "max_y_approx": approx_text(max_y),
                "min_y_minus_1": fraction_text(min_y - 1),
                "all_y_gt_1": int(all_y_gt_1),
                "s_h_is_valley": int(reflected_valley_index is not None),
                "reflected_valley_index": "" if reflected_valley_index is None else reflected_valley_index,
                "reflected_transition_type": reflected_transition,
                "reflected_transition_is_A_to_B": int(reflected_transition == "A->B"),
                "argmin_valley_count": len(argmin_indices),
                "argmin_transition_types": ",".join(argmin_transition_types),
                "all_global_valley_argmins_at_A_to_B": int(not non_ab_argmins),
                "non_A_to_B_argmin_count": len(non_ab_argmins),
            }
        )
        for index in argmin_indices:
            phase = valleys[index]
            transition = transition_type(blocks, index)
            value = valley_values[index]
            argmin_rows.append(
                {
                    "n": n,
                    "u": u_defect,
                    "h": h,
                    "p": p,
                    "kappa": kappa,
                    "s_h": s_h,
                    "valley_index": index,
                    "valley_phase": phase,
                    "block_prev": blocks[index - 1],
                    "block_current": blocks[index],
                    "transition_type": transition,
                    "is_A_to_B": int(transition == "A->B"),
                    "y_value": fraction_text(value),
                    "y_minus_1": fraction_text(value - 1),
                    "y_value_approx": approx_text(value),
                    "is_reflected_valley": int(phase == s_h),
                }
            )
    rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"])))
    argmin_rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"]), int(row["valley_index"])))
    return rows, argmin_rows


def summary_markdown(
    rows: list[dict[str, object]],
    argmin_rows: list[dict[str, object]],
    *,
    output_prefix: Path,
) -> str:
    all_y_count = sum(int(row["all_y_gt_1"]) for row in rows)
    reflected_valley_count = sum(int(row["s_h_is_valley"]) for row in rows)
    reflected_ab_count = sum(int(row["reflected_transition_is_A_to_B"]) for row in rows)
    argmin_ab_count = sum(int(row["all_global_valley_argmins_at_A_to_B"]) for row in rows)
    reflected_ok_count = sum(int(row["reflected_ok"]) for row in rows)
    non_ab_rows = [row for row in rows if int(row["non_A_to_B_argmin_count"]) > 0]

    by_row: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        by_row[(int(row["n"]), int(row["u"]))].append(row)

    lines = [
        "# Valley Transition Audit",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        f"Argmin details: [{output_prefix.name}_argmins.csv]({output_prefix.name}_argmins.csv)",
        f"Failures: [{output_prefix.name}_failures.csv]({output_prefix.name}_failures.csv)",
        "",
        "## Panel Summary",
        "",
        f"- samples: `{len(rows)}`",
        f"- reflected equality `rDelta == s_h`: `{reflected_ok_count}/{len(rows)}`",
        f"- `s_h` is a valley: `{reflected_valley_count}/{len(rows)}`",
        f"- reflected transition is `A->B`: `{reflected_ab_count}/{len(rows)}`",
        f"- all valley values satisfy `y_q > 1`: `{all_y_count}/{len(rows)}`",
        f"- all global valley argmins at `A->B`: `{argmin_ab_count}/{len(rows)}`",
        f"- argmin detail rows: `{len(argmin_rows)}`",
        f"- rows with non-`A->B` global valley argmin: `{len(non_ab_rows)}`",
        "",
        "## Row Notes",
        "",
    ]
    for (n, u), items in sorted(by_row.items()):
        h_fail = [
            int(row["h"])
            for row in items
            if not int(row["all_y_gt_1"]) or not int(row["all_global_valley_argmins_at_A_to_B"])
        ]
        transitions = sorted({str(row["reflected_transition_type"]) for row in items})
        lines.append(
            "- "
            f"`({n},{u})`: samples `{len(items)}`, reflected transitions `{transitions}`, "
            f"diagnostic fail h `{h_fail}`"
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

    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    argmin_csv = args.output_prefix.parent / f"{args.output_prefix.name}_argmins.csv"
    failure_csv = args.output_prefix.parent / f"{args.output_prefix.name}_failures.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"

    rows: list[dict[str, object]] = []
    argmin_rows: list[dict[str, object]] = []
    cases = [
        case
        for case in parse_cases_spec(args.cases)
        if include_rows is None or (case[0], case[1]) in include_rows
    ]
    with (
        StreamingCsvWriter(output_csv) as row_writer,
        StreamingCsvWriter(argmin_csv) as argmin_writer,
        StreamingCsvWriter(failure_csv) as failure_writer,
    ):
        for index, case in enumerate(cases, start=1):
            print(f"starting case={case[0]}:{case[1]} index={index}/{len(cases)}", flush=True)
            case_rows, case_argmins = build_case_rows(case=case, h_values=h_values)
            rows.extend(case_rows)
            argmin_rows.extend(case_argmins)
            row_writer.write_rows(case_rows)
            argmin_writer.write_rows(case_argmins)
            failure_writer.write_rows(
                [
                    row
                    for row in case_rows
                    if not int(row["all_y_gt_1"])
                    or not int(row["all_global_valley_argmins_at_A_to_B"])
                    or not int(row["s_h_is_valley"])
                ]
            )
            print(
                f"streamed case={case[0]}:{case[1]} samples={len(case_rows)} "
                f"argmins={len(case_argmins)}",
                flush=True,
            )

    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows, argmin_rows, output_prefix=args.output_prefix))

    print(f"rows_written={output_csv}")
    print(f"argmins_written={argmin_csv}")
    print(f"summary_written={output_md}")
    print(f"sample_count={len(rows)}")
    print(f"argmin_count={len(argmin_rows)}")


if __name__ == "__main__":
    main()
