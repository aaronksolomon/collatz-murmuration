"""Targeted two-arc Green-kernel frontier diagnostic for ABC Layer 2 section 20."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cycle_coordinate_vector, cycle_denominator, rho_vector, uniform_ab_parity_vector
from tools.probe_ab_sturmian_layer import DEFAULT_CENTERED_GATE
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values, parse_row_filter
from tools.probe_abc_layer2_p2_slack_difference import defect_delta_parameter

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/two_arc_green_frontier_20260703"
DEFAULT_CASES = "1997:1259:84:53,3929:2477:84:53,7205:4545:84:53"


@dataclass(frozen=True)
class RowStatic:
    word: tuple[int, ...]
    rho_values: tuple[int, ...]
    denominator: int
    fixed_points: tuple[Fraction, ...]
    active_wells: tuple[int, ...]


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def parse_fraction_text(text: str) -> Fraction:
    if "/" in text:
        num_text, den_text = text.split("/", 1)
        return Fraction(int(num_text), int(den_text))
    return Fraction(int(text), 1)


def approx_text(value: Fraction) -> str:
    return f"{float(value):.6g}"


def sign_text(value: Fraction) -> str:
    if value > 0:
        return "+"
    if value < 0:
        return "-"
    return "0"


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def parse_cases_spec(spec: str) -> tuple[tuple[int, int, int, int], ...]:
    cases: list[tuple[int, int, int, int]] = []
    for chunk in spec.split(","):
        item = chunk.strip()
        if not item:
            continue
        n_text, u_text, p_text, q_text = item.split(":")
        cases.append((int(n_text), int(u_text), int(p_text), int(q_text)))
    if not cases:
        raise ValueError("expected at least one case")
    return tuple(cases)


def nearest_min_phase(n: int, p: int, phases: tuple[int, ...]) -> int:
    return min(phases, key=lambda phase: (cyclic_distance(n, phase, p), (phase - p) % n))


def cyclic_distance(n: int, a: int, b: int) -> int:
    forward = (a - b) % n
    backward = (b - a) % n
    return min(forward, backward)


@lru_cache(maxsize=None)
def pow3(exp: int) -> int:
    return 3**exp


@lru_cache(maxsize=None)
def pow2(exp: int) -> int:
    return 1 << exp


@lru_cache(maxsize=None)
def build_row_static(n: int, u: int) -> RowStatic:
    word = uniform_ab_parity_vector(n, u)
    rho_values = rho_vector(word)
    denominator = cycle_denominator(word)
    fixed_points = cycle_coordinate_vector(word)
    floor_value = min(fixed_points)
    active_wells = tuple(index for index, value in enumerate(fixed_points) if value == floor_value)
    return RowStatic(
        word=word,
        rho_values=rho_values,
        denominator=denominator,
        fixed_points=fixed_points,
        active_wells=active_wells,
    )


def shifted_word(word: tuple[int, ...], *, shift: int) -> tuple[int, ...]:
    length = len(word)
    return tuple(word[(index + shift) % length] for index in range(length))


def transport_to_target(
    shifted_bits: tuple[int, ...],
    *,
    source_phase: int,
    target_phase: int,
) -> tuple[Fraction, Fraction]:
    length = len(shifted_bits)
    coeff = Fraction(1, 1)
    offset = Fraction(0, 1)
    phase = source_phase
    if target_phase == source_phase:
        return coeff, offset
    for _step in range(1, length + 1):
        bit = shifted_bits[phase]
        coeff = Fraction(1 + 2 * bit, 2) * coeff
        offset = Fraction(1 + 2 * bit, 2) * offset + Fraction(bit, 2)
        phase = (phase + 1) % length
        if phase == target_phase:
            return coeff, offset
    raise ValueError("failed to reach target phase")


def prefix_ones(bits: tuple[int, ...]) -> tuple[int, ...]:
    total = 0
    values = [0]
    for bit in bits:
        total += bit
        values.append(total)
    return tuple(values)


def interval_ones(prefix: tuple[int, ...], *, n: int, start: int, stop: int) -> int:
    if stop >= start:
        return prefix[stop] - prefix[start]
    return (prefix[n] - prefix[start]) + prefix[stop]


def interval_product(prefix: tuple[int, ...], *, n: int, start: int, stop: int) -> Fraction:
    length = (stop - start) % n
    ones = interval_ones(prefix, n=n, start=start, stop=stop)
    return Fraction(pow3(ones), pow2(length))


def in_forward_open_closed(*, start: int, stop: int, phase: int, n: int) -> bool:
    if phase == start:
        return False
    return ((phase - start) % n) <= ((stop - start) % n)


def append_sample(sample: list[int], phase: int, *, limit: int = 8) -> None:
    if len(sample) < limit:
        sample.append(phase)


def build_rows(  # noqa: C901
    *,
    cases_spec: str,
    h_values: tuple[int, ...],
    include_rows: set[tuple[int, int]] | None,
    progress_every: int = 0,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    summary_rows: list[dict[str, object]] = []
    arc_rows: list[dict[str, object]] = []
    all_cases = [
        (n, u_defect, parent_p, parent_q)
        for n, u_defect, parent_p, parent_q in parse_cases_spec(cases_spec)
        if include_rows is None or (n, u_defect) in include_rows
    ]
    completed = 0
    total = len(all_cases) * len(h_values)

    for n, u_defect, parent_p, parent_q in all_cases:
        defect = parent_q * n - parent_p * u_defect
        delta_param = defect_delta_parameter(defect=defect, parent_p=parent_p)
        if delta_param is None or delta_param <= 0:
            raise ValueError(f"row ({n},{u_defect}) is not a positive-defect same-cylinder row")

        u_baseline = u_defect + delta_param
        baseline_defect = parent_q * n - parent_p * u_baseline
        if baseline_defect != 1:
            raise ValueError(f"same-n baseline for ({n},{u_defect}) is not determinant one")

        baseline = build_row_static(n, u_baseline)
        defect_row = build_row_static(n, u_defect)
        p = parent_p + 2
        epsilon_0 = Fraction(DEFAULT_CENTERED_GATE, n)
        epsilon_delta = Fraction(DEFAULT_CENTERED_GATE, n)

        for h in h_values:
            b = (p + h) % n
            baseline_bits = shifted_word(baseline.word, shift=b)
            defect_bits = shifted_word(defect_row.word, shift=b)
            defect_prefix = prefix_ones(defect_bits)

            min_phases = tuple((phase - b) % n for phase in baseline.active_wells)
            r0 = nearest_min_phase(n, p, min_phases)
            m_a_0 = min(baseline.fixed_points[(phase + b) % n] for phase in min_phases)
            x_2_0 = baseline.fixed_points[(2 + b) % n]
            y_2_0 = x_2_0 - m_a_0

            coeff_0, offset_0 = transport_to_target(baseline_bits, source_phase=2, target_phase=p)
            coeff_delta, offset_delta = transport_to_target(defect_bits, source_phase=2, target_phase=p)
            if coeff_0.denominator != pow2(parent_p) or coeff_delta.denominator != pow2(parent_p):
                raise ValueError("unexpected denominator in parent-segment transport")
            pi_star_0 = coeff_0.numerator
            pi_star_delta = coeff_delta.numerator
            c_star_0 = offset_0 * pow2(parent_p)
            c_star_delta = offset_delta * pow2(parent_p)
            if c_star_0.denominator != 1 or c_star_delta.denominator != 1:
                raise ValueError("unexpected non-integral parent transport constant")
            segment_match = int(
                pi_star_0 == pi_star_delta and int(c_star_0) == int(c_star_delta)
            )

            lambda_star = Fraction(pow2(parent_p), pi_star_0) - 1
            mu_delta = Fraction(pow2(parent_p), pi_star_0) + epsilon_delta
            psi_0 = (lambda_star + epsilon_0) * m_a_0 - y_2_0 - Fraction(int(c_star_0), pi_star_0)
            a_delta = Fraction(pow3(u_defect), pow2(n))
            closure_rhs = (1 - a_delta) * (psi_0 + (epsilon_delta - epsilon_0) * m_a_0)

            r_2_to_r0 = interval_product(defect_prefix, n=n, start=2, stop=r0)
            r_r0_to_2 = interval_product(defect_prefix, n=n, start=r0, stop=2)
            arc_r0_to_2_sign_value = 1 - mu_delta * r_2_to_r0
            arc_2_to_r0_sign_value = r_r0_to_2 - mu_delta

            flip_positions_pos_arc_r0_to_2: list[int] = []
            flip_positions_neg_arc_r0_to_2: list[int] = []
            flip_positions_pos_arc_2_to_r0: list[int] = []
            flip_positions_neg_arc_2_to_r0: list[int] = []
            flip_pos_count_arc_r0_to_2 = 0
            flip_neg_count_arc_r0_to_2 = 0
            flip_pos_count_arc_2_to_r0 = 0
            flip_neg_count_arc_2_to_r0 = 0

            sum_kf_arc_r0_to_2 = Fraction(0, 1)
            sum_kf_arc_2_to_r0 = Fraction(0, 1)
            flip_count_total = 0

            for k, (bit_0, bit_delta) in enumerate(zip(baseline_bits, defect_bits, strict=False)):
                if bit_0 == bit_delta:
                    continue
                flip_count_total += 1
                x_k_0 = baseline.fixed_points[(k + b) % n]
                forcing = Fraction(bit_delta - bit_0, 1) * (x_k_0 + Fraction(1, 2))
                source_phase = (k + 1) % n

                if in_forward_open_closed(start=r0, stop=2, phase=source_phase, n=n):
                    kernel = (
                        interval_product(defect_prefix, n=n, start=source_phase, stop=2)
                        * arc_r0_to_2_sign_value
                    )
                    sum_kf_arc_r0_to_2 += kernel * forcing
                    if bit_delta > bit_0:
                        flip_pos_count_arc_r0_to_2 += 1
                        append_sample(flip_positions_pos_arc_r0_to_2, k)
                    else:
                        flip_neg_count_arc_r0_to_2 += 1
                        append_sample(flip_positions_neg_arc_r0_to_2, k)
                else:
                    kernel = (
                        interval_product(defect_prefix, n=n, start=source_phase, stop=r0)
                        * arc_2_to_r0_sign_value
                    )
                    sum_kf_arc_2_to_r0 += kernel * forcing
                    if bit_delta > bit_0:
                        flip_pos_count_arc_2_to_r0 += 1
                        append_sample(flip_positions_pos_arc_2_to_r0, k)
                    else:
                        flip_neg_count_arc_2_to_r0 += 1
                        append_sample(flip_positions_neg_arc_2_to_r0, k)

            sum_kf_total = sum_kf_arc_r0_to_2 + sum_kf_arc_2_to_r0

            summary_rows.append(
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
                    "r0": r0,
                    "baseline_min_phase_count": len(min_phases),
                    "baseline_min_phases": jsonish(min_phases),
                    "baseline_min_phase_minus_p_mod_n": (r0 - p) % n,
                    "segment_match_flag": segment_match,
                    "Pi_star_baseline": pi_star_0,
                    "Pi_star_defect": pi_star_delta,
                    "C_star_baseline": int(c_star_0),
                    "C_star_defect": int(c_star_delta),
                    "epsilon_0": fraction_text(epsilon_0),
                    "epsilon_delta": fraction_text(epsilon_delta),
                    "mu_delta": fraction_text(mu_delta),
                    "A_delta": fraction_text(a_delta),
                    "m_A_0": fraction_text(m_a_0),
                    "x_2_0": fraction_text(x_2_0),
                    "y_2_0": fraction_text(y_2_0),
                    "Psi_0": fraction_text(psi_0),
                    "R_2_to_r0": fraction_text(r_2_to_r0),
                    "R_r0_to_2": fraction_text(r_r0_to_2),
                    "arc_r0_to_2_sign": sign_text(arc_r0_to_2_sign_value),
                    "arc_2_to_r0_sign": sign_text(arc_2_to_r0_sign_value),
                    "flip_count_total": flip_count_total,
                    "flip_pos_arc_r0_to_2": flip_pos_count_arc_r0_to_2,
                    "flip_neg_arc_r0_to_2": flip_neg_count_arc_r0_to_2,
                    "flip_pos_arc_2_to_r0": flip_pos_count_arc_2_to_r0,
                    "flip_neg_arc_2_to_r0": flip_neg_count_arc_2_to_r0,
                    "sum_KF_arc_r0_to_2": fraction_text(sum_kf_arc_r0_to_2),
                    "sum_KF_arc_2_to_r0": fraction_text(sum_kf_arc_2_to_r0),
                    "sum_KF_total": fraction_text(sum_kf_total),
                    "closure_rhs": fraction_text(closure_rhs),
                    "contrast_minus_rhs": fraction_text(sum_kf_total - closure_rhs),
                    "criterion_pass": int(sum_kf_total > closure_rhs),
                }
            )

            arc_payloads = (
                (
                    "arc_r0_to_2",
                    sign_text(arc_r0_to_2_sign_value),
                    flip_positions_pos_arc_r0_to_2,
                    flip_positions_neg_arc_r0_to_2,
                    sum_kf_arc_r0_to_2,
                ),
                (
                    "arc_2_to_r0",
                    sign_text(arc_2_to_r0_sign_value),
                    flip_positions_pos_arc_2_to_r0,
                    flip_positions_neg_arc_2_to_r0,
                    sum_kf_arc_2_to_r0,
                ),
            )

            for arc_name, arc_sign, pos_phases, neg_phases, arc_sum in arc_payloads:
                arc_rows.append(
                    {
                        "n": n,
                        "u": u_defect,
                        "baseline_u": u_baseline,
                        "parent_P": parent_p,
                        "parent_Q": parent_q,
                        "Delta": delta_param,
                        "h": h,
                        "p": p,
                        "r0": r0,
                        "arc_name": arc_name,
                        "arc_sign": arc_sign,
                        "flip_pos_count": flip_pos_count_arc_r0_to_2
                        if arc_name == "arc_r0_to_2"
                        else flip_pos_count_arc_2_to_r0,
                        "flip_neg_count": flip_neg_count_arc_r0_to_2
                        if arc_name == "arc_r0_to_2"
                        else flip_neg_count_arc_2_to_r0,
                        "flip_pos_sample": jsonish(tuple(pos_phases)),
                        "flip_neg_sample": jsonish(tuple(neg_phases)),
                        "sum_KF_arc": fraction_text(arc_sum),
                    }
                )

            completed += 1
            if progress_every > 0 and completed % progress_every == 0:
                print(
                    f"progress completed={completed}/{total} row={n}:{u_defect} h={h}",
                    flush=True,
                )

    summary_rows.sort(key=lambda row: (int(row["parent_P"]), int(row["Delta"]), int(row["n"]), int(row["h"])))
    arc_rows.sort(
        key=lambda row: (
            int(row["parent_P"]),
            int(row["Delta"]),
            int(row["n"]),
            int(row["h"]),
            str(row["arc_name"]),
        )
    )
    return summary_rows, arc_rows


def summary_markdown(rows: list[dict[str, object]]) -> str:
    by_row: dict[tuple[int, int], list[dict[str, object]]] = {}
    for row in rows:
        by_row.setdefault((int(row["n"]), int(row["u"])), []).append(row)

    lines = [
        "# Two-Arc Green Frontier Panel",
        "",
        (
            "This section 20 probe compares each positive-defect same-cylinder row "
            "`(n,u)` to the same-`n` determinant-one baseline `(n,u+Delta)`. "
            "It uses the baseline old minimizer `r0`, computes the two-arc Green "
            "kernel signs, and aggregates the weighted contrast "
            "`sum_k K_Delta(k) F_k^Delta` against the closure margin."
        ),
        "",
        "## Read",
        "",
    ]

    segment_ok = sum(int(row["segment_match_flag"]) for row in rows)
    lines.append(
        f"- parent-segment match on sampled panel: `{segment_ok}/{len(rows)}` row/h samples"
    )

    criterion_pass_total = sum(int(row["criterion_pass"]) for row in rows)
    lines.append(
        f"- closure inequality `sum K F > closure_rhs`: `{criterion_pass_total}/{len(rows)}` row/h samples"
    )

    lines.append("")
    lines.append("## Row Summary")
    for (n, u), items in sorted(by_row.items()):
        items.sort(key=lambda item: int(item["h"]))
        pass_count = sum(int(item["criterion_pass"]) for item in items)
        h0 = items[0]
        contrast_values = [parse_fraction_text(str(item["contrast_minus_rhs"])) for item in items]
        lines.append(
            "- "
            f"`({n},{u})` vs baseline `({n},{h0['baseline_u']})`: "
            f"`r0(h=0)={h0['r0']}`, "
            f"arc signs `({h0['arc_r0_to_2_sign']},{h0['arc_2_to_r0_sign']})`, "
            f"criterion `{pass_count}/{len(items)}`, "
            f"`contrast-rhs` range "
            f"`[{approx_text(min(contrast_values))}, {approx_text(max(contrast_values))}]`"
        )

    lines.append("")
    lines.append("## Notes")
    lines.append(
        "- `arc_r0_to_2_sign` corresponds to the arc with source phases in the forward interval `(r0,2]`."
    )
    lines.append(
        "- `arc_2_to_r0_sign` corresponds to the complementary forward interval `(2,r0]`."
    )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--max-h", type=int, default=16)
    parser.add_argument("--h-values", default="")
    parser.add_argument("--include-rows", default="")
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    include_rows = parse_row_filter(args.include_rows)
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(0, args.max_h + 1))

    summary_rows, arc_rows = build_rows(
        cases_spec=args.cases,
        h_values=h_values,
        include_rows=include_rows,
        progress_every=args.progress_every,
    )
    summary_csv = args.output_prefix.parent / f"{args.output_prefix.name}.csv"
    arc_csv = args.output_prefix.parent / f"{args.output_prefix.name}_arcs.csv"
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(summary_csv, summary_rows)
    append_csv_rows(arc_csv, arc_rows)
    summary_md.parent.mkdir(parents=True, exist_ok=True)
    summary_md.write_text(summary_markdown(summary_rows))

    print(f"panel_written={summary_csv}")
    print(f"arcs_written={arc_csv}")
    print(f"summary_written={summary_md}")
    print(f"row_count={len(summary_rows)}")
    print(f"arc_row_count={len(arc_rows)}")


if __name__ == "__main__":
    main()
