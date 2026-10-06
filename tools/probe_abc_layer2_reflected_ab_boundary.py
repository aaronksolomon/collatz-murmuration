"""Reflected A->B boundary eligibility diagnostic for ABC Layer 2."""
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

from collatz.cycles import affine_for_parity_vector, uniform_ab_parity_vector
from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values, parse_row_filter
from tools.probe_abc_layer2_p2_slack_difference import defect_delta_parameter
from tools.probe_abc_layer2_two_arc_green_frontier import parse_cases_spec, shifted_word

DEFAULT_CASES = "1997:1259:84:53"
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/reflected_ab_boundary_20260704")


def fast_cycle_coordinate_vector(bits: tuple[int, ...]) -> tuple[Fraction, ...]:
    values = [affine_for_parity_vector(bits).fixed_point()]
    for bit in bits[:-1]:
        values.append((3 * values[-1] + 1) / 2 if bit else values[-1] / 2)
    return tuple(values)


def cyclic_distance(n: int, a: int, b: int) -> int:
    return min((a - b) % n, (b - a) % n)


def modal_value(values: list[int]) -> int:
    counts = Counter(values)
    return max(counts.items(), key=lambda item: (item[1], -item[0]))[0]


def local_bits(bits: tuple[int, ...], phase: int, *, radius: int = 2) -> str:
    n = len(bits)
    return "".join(str(bits[(phase + offset) % n]) for offset in range(-radius, radius + 1))


def valley_phases(bits: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(index for index, bit in enumerate(bits) if bits[index - 1] == 0 and bit == 1)


def outgoing_block(bits: tuple[int, ...], phase: int) -> str:
    n = len(bits)
    one_run = 0
    while one_run < n and bits[(phase + one_run) % n] == 1:
        one_run += 1
    if one_run == 1 and bits[(phase + 1) % n] == 0:
        return "A"
    if one_run == 2 and bits[(phase + 2) % n] == 0:
        return "B"
    return f"run{one_run}"


def block_context(bits: tuple[int, ...], phase: int) -> tuple[str, str, str]:
    valleys = valley_phases(bits)
    if phase not in valleys:
        return "", "", "not_valley"
    index = valleys.index(phase)
    blocks = tuple(outgoing_block(bits, valley) for valley in valleys)
    prev_block = blocks[index - 1]
    curr_block = blocks[index]
    return prev_block, curr_block, f"{prev_block}->{curr_block}"


def a_to_b_phases(bits: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(phase for phase in valley_phases(bits) if local_bits(bits, phase) == "10110")


def nearest_phase(n: int, target: int, phases: tuple[int, ...]) -> int | None:
    if not phases:
        return None
    return min(phases, key=lambda phase: (cyclic_distance(n, phase, target), (phase - target) % n))


def compact_ints(values: tuple[int, ...], *, limit: int = 24) -> str:
    if len(values) <= limit:
        return ",".join(str(value) for value in values)
    head = ",".join(str(value) for value in values[:limit])
    return f"{head},...;count={len(values)}"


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

    u_baseline = u_defect + delta_param
    baseline_word = uniform_ab_parity_vector(n, u_baseline)
    defect_word = uniform_ab_parity_vector(n, u_defect)
    baseline_values = fast_cycle_coordinate_vector(baseline_word)
    defect_values = fast_cycle_coordinate_vector(defect_word)
    p = parent_p + 2

    scratch: list[dict[str, object]] = []
    for h in h_values:
        b = (p + h) % n
        shifted_baseline_values = tuple(baseline_values[(phase + b) % n] for phase in range(n))
        shifted_defect_values = tuple(defect_values[(phase + b) % n] for phase in range(n))
        m_a_0 = min(shifted_baseline_values)
        min_phases_0 = tuple(phase for phase, value in enumerate(shifted_baseline_values) if value == m_a_0)
        m_a_delta = min(shifted_defect_values)
        min_phases_delta = tuple(
            phase for phase, value in enumerate(shifted_defect_values) if value == m_a_delta
        )
        r0 = min(min_phases_0, key=lambda phase: (cyclic_distance(n, phase, p), (phase - p) % n))
        r_delta = min(
            min_phases_delta,
            key=lambda phase: (cyclic_distance(n, phase, r0), (phase - r0) % n),
        )
        scratch.append(
            {
                "h": h,
                "b": b,
                "rDelta": r_delta,
                "shifted_bits": shifted_word(defect_word, shift=b),
                "kappa_from_rDelta": (r_delta - p + h) % n,
            }
        )

    kappa = modal_value([int(row["kappa_from_rDelta"]) for row in scratch])
    rows: list[dict[str, object]] = []
    all_nearest_kappas: list[int] = []
    all_a_to_b_kappas: set[int] = set()
    for item in scratch:
        h = int(item["h"])
        bits = item["shifted_bits"]
        s_h = (p + kappa - h) % n
        prev_block, curr_block, transition = block_context(bits, s_h)
        phases = a_to_b_phases(bits)
        nearest = nearest_phase(n, s_h, phases)
        nearest_kappa = "" if nearest is None else (nearest - p + h) % n
        if nearest is not None:
            all_nearest_kappas.append(int(nearest_kappa))
        a_to_b_kappas = tuple(sorted({(phase - p + h) % n for phase in phases}))
        all_a_to_b_kappas.update(a_to_b_kappas)
        rows.append(
            {
                "n": n,
                "u": u_defect,
                "parent_n": parent_p,
                "parent_u": parent_q,
                "baseline_u": u_baseline,
                "Delta": delta_param,
                "h": h,
                "p": p,
                "kappa": kappa,
                "s_h": s_h,
                "rDelta": item["rDelta"],
                "local_bits_at_s_h": local_bits(bits, s_h),
                "prev_block_at_s_h": prev_block,
                "curr_block_at_s_h": curr_block,
                "transition_type_at_s_h": transition,
                "is_A_to_B_at_s_h": int(transition == "A->B"),
                "all_A_to_B_phases": compact_ints(phases),
                "A_to_B_phase_count": len(phases),
                "nearest_A_to_B_phase_to_s_h": "" if nearest is None else nearest,
                "nearest_A_to_B_distance_to_s_h": "" if nearest is None else cyclic_distance(n, nearest, s_h),
                "kappa_from_s_h": (s_h - p + h) % n,
                "nearest_A_to_B_kappa": nearest_kappa,
                "kappa_from_rDelta": item["kappa_from_rDelta"],
                "a_to_b_kappas": compact_ints(a_to_b_kappas),
                "kappa_in_A_to_B_kappas": int(kappa in a_to_b_kappas),
            }
        )

    summary = {
        "row": f"({n},{u_defect})",
        "parent": f"{parent_p}/{parent_q}",
        "sample_count": len(rows),
        "unique_kappa_values": compact_ints(tuple(sorted({int(row['kappa']) for row in rows}))),
        "unique_kappa_from_rDelta_values": compact_ints(
            tuple(sorted({int(row["kappa_from_rDelta"]) for row in rows}))
        ),
        "unique_nearest_A_to_B_kappa_values": compact_ints(tuple(sorted(set(all_nearest_kappas)))),
        "unique_kappa_from_AtoB_values": compact_ints(tuple(sorted(all_a_to_b_kappas))),
        "all_s_h_A_to_B": sum(int(row["is_A_to_B_at_s_h"]) for row in rows),
        "all_kappa_in_A_to_B_kappas": sum(int(row["kappa_in_A_to_B_kappas"]) for row in rows),
    }
    return rows, summary


def summary_markdown(
    rows: list[dict[str, object]],
    aggregate_rows: list[dict[str, object]],
    *,
    output_prefix: Path,
) -> str:
    hits = sum(int(row["is_A_to_B_at_s_h"]) for row in rows)
    kappa_hits = sum(int(row["kappa_in_A_to_B_kappas"]) for row in rows)
    nearest_zero = sum(str(row["nearest_A_to_B_distance_to_s_h"]) == "0" for row in rows)
    lines = [
        "# Reflected AB-Boundary Diagnostic",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        f"Aggregate: [{output_prefix.name}_aggregate.csv]({output_prefix.name}_aggregate.csv)",
        "",
        "## Panel Summary",
        "",
        f"- samples: `{len(rows)}`",
        f"- local `s_h` cylinder is `A->B`: `{hits}/{len(rows)}`",
        f"- `kappa` appears among `A->B` boundary offsets: `{kappa_hits}/{len(rows)}`",
        f"- nearest `A->B` boundary is exactly `s_h`: `{nearest_zero}/{len(rows)}`",
        "",
        "## Row Summary",
        "",
    ]
    for row in aggregate_rows:
        lines.append(
            "- "
            f"`{row['row']}` parent `{row['parent']}`: "
            f"kappa `{row['unique_kappa_values']}`, "
            f"nearest A->B kappas `{row['unique_nearest_A_to_B_kappa_values']}`, "
            f"`s_h` A->B `{row['all_s_h_A_to_B']}/{row['sample_count']}`"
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
        print(f"building case={case[0]}:{case[1]}", flush=True)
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
    print(f"rows_written={output_csv}")
    print(f"aggregate_written={aggregate_csv}")
    print(f"summary_written={output_md}")
    print(f"sample_count={len(rows)}")


if __name__ == "__main__":
    main()
