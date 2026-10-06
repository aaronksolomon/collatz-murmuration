"""Near-integer audit for a Layer 2 boundary cancellation example."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import (
    affine_for_parity_vector,
    cycle_denominator,
    cyclic_numerator,
    rotate_parity_vector,
    uniform_ab_parity_vector,
)
from tools.probe_ab_sturmian_layer import build_transport_table_to_entrance
from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows, fraction_text

DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/near_cycle_integer_4701_2965_h32_20260704")

FIELDNAMES = (
    "record_type",
    "label",
    "phase",
    "Q",
    "alpha",
    "beta",
    "alpha_minus_beta",
    "q_p",
    "q_p_nearest_integer",
    "q_p_distance_to_integer",
    "q_p_distance_approx",
    "q_2",
    "q_2_nearest_integer",
    "q_2_distance_to_integer",
    "q_2_distance_approx",
    "rotation_index",
    "candidate_integer",
    "candidate_first_bit_expected",
    "fixed_point_distance_to_integer",
    "fixed_point_distance_approx",
    "affine_residual_rho_minus_DX",
    "one_cycle_displacement",
    "one_cycle_displacement_approx",
    "parity_follow_length",
    "first_bad_state",
    "expected_bit_at_failure",
)


def base_row(*, alpha: int, beta: int) -> dict[str, object]:
    row = {field: "" for field in FIELDNAMES}
    row.update(
        {
            "alpha": alpha,
            "beta": beta,
            "alpha_minus_beta": alpha - beta,
        }
    )
    return row


def approx(value: Fraction) -> str:
    return f"{float(value):.12g}"


def accelerated_step(value: int) -> int:
    return value // 2 if value % 2 == 0 else (3 * value + 1) // 2


def follow_length(value: int, bits: tuple[int, ...]) -> tuple[int, int, str]:
    current = value
    for index, bit in enumerate(bits):
        if current % 2 != bit:
            return index, current, str(bit)
        current = accelerated_step(current)
    return len(bits), current, ""


def nearest_integer(value: Fraction) -> int:
    floor_value = value.numerator // value.denominator
    return min((floor_value, floor_value + 1), key=lambda candidate: abs(value - candidate))


def nearest_integer_with_parity(value: Fraction, parity: int) -> int:
    floor_value = value.numerator // value.denominator
    candidates = [candidate for candidate in range(max(0, floor_value - 4), floor_value + 6) if candidate % 2 == parity]
    return min(candidates, key=lambda candidate: abs(value - candidate))


def build_rows(*, n: int, u: int, parent_p: int, h: int, alpha: int, beta: int) -> tuple[list[dict[str, object]], str]:
    p = parent_p + 2
    b = (p + h) % n
    word = uniform_ab_parity_vector(n, u)
    denominator = cycle_denominator(word)
    transports = build_transport_table_to_entrance(word, entrance=b)
    p_entry = transports[p]
    t_entry = transports[2]

    rows: list[dict[str, object]] = []
    endpoint_candidates = (
        ("beta_cap_last", beta),
        ("alpha_order_first", alpha),
        ("gap_midpoint", (alpha + beta) // 2),
    )
    for label, q_value in endpoint_candidates:
        q_p = Fraction((1 << p_entry.ell) * q_value - p_entry.offset, p_entry.pow3_odd)
        q_2 = Fraction((1 << t_entry.ell) * q_value - t_entry.offset, t_entry.pow3_odd)
        entrance_bits = rotate_parity_vector(word, b)
        follow, bad_state, expected = follow_length(q_value, entrance_bits)
        row = base_row(alpha=alpha, beta=beta)
        row.update(
            {
                "record_type": "endpoint_Q",
                "label": label,
                "phase": "entrance",
                "Q": q_value,
                "q_p": fraction_text(q_p),
                "q_p_nearest_integer": nearest_integer(q_p),
                "q_p_distance_to_integer": fraction_text(abs(q_p - nearest_integer(q_p))),
                "q_p_distance_approx": approx(abs(q_p - nearest_integer(q_p))),
                "q_2": fraction_text(q_2),
                "q_2_nearest_integer": nearest_integer(q_2),
                "q_2_distance_to_integer": fraction_text(abs(q_2 - nearest_integer(q_2))),
                "q_2_distance_approx": approx(abs(q_2 - nearest_integer(q_2))),
                "parity_follow_length": follow,
                "first_bad_state": bad_state,
                "expected_bit_at_failure": expected,
            }
        )
        rows.append(row)

    for phase_name, phase in (("phase2", 2), ("parent_anchor_p", p), ("rDelta", 2150), ("r0", 4669), ("entrance_b", b)):
        rotation_index = (b + phase) % n
        bits = rotate_parity_vector(word, rotation_index)
        rho = cyclic_numerator(bits)
        affine = affine_for_parity_vector(bits)
        if affine.offset != rho:
            raise ValueError("unexpected affine numerator mismatch")
        fixed = Fraction(rho, denominator)
        nearest = nearest_integer(fixed)
        parity_nearest = nearest_integer_with_parity(fixed, bits[0])
        for candidate_label, candidate in (("nearest_affine", nearest), ("nearest_parity_compatible", parity_nearest)):
            residual = rho - denominator * candidate
            follow, bad_state, expected = follow_length(candidate, bits)
            row = base_row(alpha=alpha, beta=beta)
            row.update(
                {
                    "record_type": "phase_affine_candidate",
                    "label": candidate_label,
                    "phase": phase_name,
                    "rotation_index": rotation_index,
                    "candidate_integer": candidate,
                    "candidate_first_bit_expected": bits[0],
                    "fixed_point_distance_to_integer": fraction_text(abs(fixed - candidate)),
                    "fixed_point_distance_approx": approx(abs(fixed - candidate)),
                    "affine_residual_rho_minus_DX": residual,
                    "one_cycle_displacement": fraction_text(Fraction(residual, 1 << n)),
                    "one_cycle_displacement_approx": approx(Fraction(residual, 1 << n)),
                    "parity_follow_length": follow,
                    "first_bad_state": bad_state,
                    "expected_bit_at_failure": expected,
                }
            )
            rows.append(row)

    summary = "\n".join(
        [
            "# Near-Cycle Integer Audit",
            "",
            f"Case: `(n,u)=({n},{u})`, parent `{parent_p}/{665}`, `h={h}`, entrance `b={b}`.",
            "",
            f"- active interval integer miss: `alpha={alpha}`, `beta={beta}`, `alpha-beta={alpha - beta}`",
            "- closest endpoint integer: `Q=531` on the cap side.",
            "- `Q=531` transports to `q_p≈647.984351139`, only `0.015648861164` below integer `648`.",
            "- But `Q=531` follows the prescribed entrance parity word for only `3` accelerated steps.",
            "- The best affine nearest integer among inspected phases is `X=1599` at the entrance phase, "
            "with one-word real displacement `≈0.048503904462`, but it has the wrong first parity bit.",
            "",
            "Interpretation: there is a concrete Layer-2 endpoint integer near miss, not a genuine integer "
            "trajectory near-cycle under the prescribed parity word.",
        ]
    ) + "\n"
    return rows, summary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    parser.add_argument("--n", type=int, default=4701)
    parser.add_argument("--u", type=int, default=2965)
    parser.add_argument("--parent-p", type=int, default=1054)
    parser.add_argument("--h", type=int, default=32)
    parser.add_argument("--alpha", type=int, default=595)
    parser.add_argument("--beta", type=int, default=531)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows, summary = build_rows(n=args.n, u=args.u, parent_p=args.parent_p, h=args.h, alpha=args.alpha, beta=args.beta)
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(output_csv, rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary)
    print(f"rows_written={output_csv}")
    print(f"summary_written={output_md}")
    print(f"row_count={len(rows)}")


if __name__ == "__main__":
    main()
