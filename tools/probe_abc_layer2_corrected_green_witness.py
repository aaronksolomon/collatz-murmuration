"""Section 21 corrected Green-witness diagnostic for ABC Layer 2."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_ab_sturmian_layer import DEFAULT_CENTERED_GATE
from tools.probe_abc_layer2_active_channel_failure_audit import (
    build_entrance_context,
    candidate_interval_audit,
    phase_thresholds,
)
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values, parse_row_filter
from tools.probe_abc_layer2_p2_slack_difference import defect_delta_parameter
from tools.probe_abc_layer2_two_arc_green_frontier import (
    build_row_static,
    cyclic_distance,
    nearest_min_phase,
    parse_cases_spec,
    shifted_word,
    transport_to_target,
)

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/corrected_green_witness_20260703"
DEFAULT_CASES = "1997:1259:84:53"


def fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def parse_fraction_text(text: str) -> Fraction:
    if "/" in text:
        num_text, den_text = text.split("/", 1)
        return Fraction(int(num_text), int(den_text))
    return Fraction(int(text), 1)


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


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


def choose_nearest_phase(anchor: int, phases: tuple[int, ...], *, n: int) -> int:
    return min(phases, key=lambda phase: (cyclic_distance(n, phase, anchor), (phase - anchor) % n))


def build_rows(
    *,
    cases_spec: str,
    h_values: tuple[int, ...],
    include_rows: set[tuple[int, int]] | None,
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for n, u_defect, parent_p, parent_q in parse_cases_spec(cases_spec):
        if include_rows is not None and (n, u_defect) not in include_rows:
            continue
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

            baseline_min_phases = tuple(sorted((phase - b) % n for phase in baseline.active_wells))
            defect_min_phases = tuple(sorted((phase - b) % n for phase in defect_row.active_wells))
            r0 = nearest_min_phase(n, p, baseline_min_phases)
            r_delta = choose_nearest_phase(r0, defect_min_phases, n=n)

            m_a_0 = baseline.fixed_points[(r0 + b) % n]
            m_a_delta = defect_row.fixed_points[(r_delta + b) % n]
            x_2_0 = baseline.fixed_points[(2 + b) % n]
            x_2_delta = defect_row.fixed_points[(2 + b) % n]
            x_r0_delta = defect_row.fixed_points[(r0 + b) % n]

            z_2 = x_2_delta - x_2_0
            z_r0 = x_r0_delta - m_a_0
            sigma_delta = x_r0_delta - m_a_delta

            coeff_0, offset_0 = transport_to_target(baseline_bits, source_phase=2, target_phase=p)
            coeff_delta, offset_delta = transport_to_target(defect_bits, source_phase=2, target_phase=p)
            if coeff_0.denominator != (1 << parent_p) or coeff_delta.denominator != (1 << parent_p):
                raise ValueError("unexpected denominator in parent-segment transport")
            pi_star_0 = coeff_0.numerator
            pi_star_delta = coeff_delta.numerator
            c_star_0 = offset_0 * (1 << parent_p)
            c_star_delta = offset_delta * (1 << parent_p)
            if c_star_0.denominator != 1 or c_star_delta.denominator != 1:
                raise ValueError("unexpected non-integral parent transport constant")

            mu_0 = Fraction(1 << parent_p, pi_star_0) + epsilon_0
            mu_delta = Fraction(1 << parent_p, pi_star_delta) + epsilon_delta
            psi_0 = mu_0 * m_a_0 - x_2_0 - Fraction(int(c_star_0), pi_star_0)
            psi_delta_direct = (
                mu_delta * m_a_delta
                - x_2_delta
                - Fraction(int(c_star_delta), pi_star_delta)
            )

            green_witness = z_2 - mu_delta * z_r0
            new_min_drop_term = mu_delta * sigma_delta
            lhs_corrected = green_witness + new_min_drop_term
            rhs = psi_0 + (epsilon_delta - epsilon_0) * m_a_0
            corrected_margin = lhs_corrected - rhs
            identity_residual = corrected_margin + psi_delta_direct
            transport_drift_term = (
                Fraction(1 << parent_p, pi_star_delta) * m_a_0
                - Fraction(1 << parent_p, pi_star_0) * m_a_0
                + Fraction(int(c_star_0), pi_star_0)
                - Fraction(int(c_star_delta), pi_star_delta)
            )
            lhs_transport_corrected = lhs_corrected - transport_drift_term
            transport_corrected_margin = lhs_transport_corrected - rhs
            transport_identity_residual = transport_corrected_margin + psi_delta_direct

            defect_threshold_pairs = phase_thresholds(
                defect_row.fixed_points,
                ab_floor=m_a_delta,
                epsilon=epsilon_delta,
            )
            entrance_context = build_entrance_context(
                word=defect_row.word,
                entrance=b,
                floor_coordinate=m_a_delta,
                threshold_pairs=defect_threshold_pairs,
            )
            audit = candidate_interval_audit(
                phase_p=p,
                comparison_t=2,
                entrance_context=entrance_context,
            )

            closure_margin = corrected_margin
            green_share = Fraction(0, 1) if closure_margin == 0 else green_witness / closure_margin
            drop_share = Fraction(0, 1) if closure_margin == 0 else new_min_drop_term / closure_margin
            transport_share = (
                Fraction(0, 1)
                if transport_corrected_margin == 0
                else transport_drift_term / transport_corrected_margin
            )

            rows.append(
                {
                    "n": n,
                    "u": u_defect,
                    "baseline_u": u_baseline,
                    "parent_P": parent_p,
                    "parent_Q": parent_q,
                    "Delta": delta_param,
                    "delta": defect,
                    "h": h,
                    "p": p,
                    "b": b,
                    "r0": r0,
                    "rDelta": r_delta,
                    "baseline_min_phases": jsonish(baseline_min_phases),
                    "defect_min_phases": jsonish(defect_min_phases),
                    "rDelta_minus_r0_mod_n": (r_delta - r0) % n,
                    "rDelta_minus_p_mod_n": (r_delta - p) % n,
                    "dist_rDelta_to_r0": cyclic_distance(n, r_delta, r0),
                    "dist_rDelta_to_p": cyclic_distance(n, r_delta, p),
                    "Pi_star_baseline": pi_star_0,
                    "Pi_star_defect": pi_star_delta,
                    "C_star_baseline": int(c_star_0),
                    "C_star_defect": int(c_star_delta),
                    "segment_match_flag": int(
                        pi_star_0 == pi_star_delta and int(c_star_0) == int(c_star_delta)
                    ),
                    "mu_0": fraction_text(mu_0),
                    "mu_delta": fraction_text(mu_delta),
                    "m_A_0": fraction_text(m_a_0),
                    "m_A_delta": fraction_text(m_a_delta),
                    "x_2_0": fraction_text(x_2_0),
                    "x_2_delta": fraction_text(x_2_delta),
                    "x_r0_delta": fraction_text(x_r0_delta),
                    "z_2": fraction_text(z_2),
                    "z_r0": fraction_text(z_r0),
                    "sigma_delta": fraction_text(sigma_delta),
                    "green_witness": fraction_text(green_witness),
                    "new_min_drop_term": fraction_text(new_min_drop_term),
                    "transport_drift_term": fraction_text(transport_drift_term),
                    "lhs_corrected": fraction_text(lhs_corrected),
                    "lhs_transport_corrected": fraction_text(lhs_transport_corrected),
                    "rhs": fraction_text(rhs),
                    "corrected_margin": fraction_text(corrected_margin),
                    "transport_corrected_margin": fraction_text(transport_corrected_margin),
                    "Psi_0": fraction_text(psi_0),
                    "Psi_delta_direct": fraction_text(psi_delta_direct),
                    "identity_residual": fraction_text(identity_residual),
                    "transport_identity_residual": fraction_text(transport_identity_residual),
                    "criterion_pass": int(lhs_corrected > rhs),
                    "transport_criterion_pass": int(lhs_transport_corrected > rhs),
                    "direct_negative": int(psi_delta_direct < 0),
                    "criterion_match_flag": int((lhs_corrected > rhs) == (psi_delta_direct < 0)),
                    "transport_criterion_match_flag": int(
                        (lhs_transport_corrected > rhs) == (psi_delta_direct < 0)
                    ),
                    "green_share_of_margin": fraction_text(green_share),
                    "drop_share_of_margin": fraction_text(drop_share),
                    "transport_share_of_exact_margin": fraction_text(transport_share),
                    "alpha_minus_beta": audit["alpha_minus_beta"],
                    "PhiZ_direct": audit["phi_z"],
                    "sign_Psi_delta_direct": sign_text(psi_delta_direct),
                    "sign_alpha_minus_beta": sign_text(parse_fraction_text(str(audit["alpha_minus_beta"]))),
                }
            )
    rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"])))
    return rows


def summary_markdown(rows: list[dict[str, object]]) -> str:
    exact_match_count = sum(parse_fraction_text(str(row["identity_residual"])) == 0 for row in rows)
    transport_exact_match_count = sum(
        parse_fraction_text(str(row["transport_identity_residual"])) == 0 for row in rows
    )
    criterion_match_count = sum(int(row["criterion_match_flag"]) for row in rows)
    transport_criterion_match_count = sum(int(row["transport_criterion_match_flag"]) for row in rows)
    alpha_match_count = sum(
        (str(row["sign_alpha_minus_beta"]) == "+" and int(row["direct_negative"]) == 1)
        or (str(row["sign_alpha_minus_beta"]) != "+" and int(row["direct_negative"]) == 0)
        for row in rows
    )
    green_positive_count = sum(parse_fraction_text(str(row["green_witness"])) > 0 for row in rows)
    drop_positive_count = sum(parse_fraction_text(str(row["new_min_drop_term"])) > 0 for row in rows)
    transport_nonzero_count = sum(parse_fraction_text(str(row["transport_drift_term"])) != 0 for row in rows)
    rdelta_offsets = sorted({int(row["rDelta_minus_r0_mod_n"]) for row in rows})
    p_offsets = sorted({int(row["rDelta_minus_p_mod_n"]) for row in rows})

    lines = [
        "# Corrected Green-Witness Diagnostic",
        "",
        "Outputs: [rows](corrected_green_witness_rows.csv), [summary](corrected_green_witness_summary.md)",
        "",
        "This Section 21 probe checks the exact decomposition",
        "",
        "```math",
        "\\Psi_\\Delta = \\Psi_0 + (\\epsilon_\\Delta-\\epsilon_0)m_A^0",
        "- (z_2-\\mu_\\Delta z_{r_0}) - \\mu_\\Delta\\sigma_\\Delta.",
        "```",
        "",
        "## Sample Answers",
        "",
        f"1. Section 21 identity residual zero on `{exact_match_count}/{len(rows)}` samples.",
        (
            f"2. Transport-corrected identity residual zero on "
            f"`{transport_exact_match_count}/{len(rows)}` samples."
        ),
        (
            f"3. Section 21 criterion `lhs_corrected > rhs` matches `Psi_Delta < 0` "
            f"on `{criterion_match_count}/{len(rows)}` samples."
        ),
        (
            f"4. Transport-corrected criterion matches `Psi_Delta < 0` on "
            f"`{transport_criterion_match_count}/{len(rows)}` samples."
        ),
        (
            f"5. `alpha_minus_beta > 0` agrees with direct negative clearance on "
            f"`{alpha_match_count}/{len(rows)}` samples."
        ),
        (
            f"6. `green_witness` is positive on `{green_positive_count}/{len(rows)}` "
            f"samples; `new_min_drop_term` is positive on "
            f"`{drop_positive_count}/{len(rows)}` samples."
        ),
        (
            f"7. Transport drift is nonzero on `{transport_nonzero_count}/{len(rows)}` "
            f"samples."
        ),
        f"8. Sampled `rDelta-r0 mod n` offsets: `{rdelta_offsets}`.",
        f"9. Sampled `rDelta-p mod n` offsets: `{p_offsets}`.",
        "",
        "## Row Notes",
    ]
    for row in rows:
        lines.append(
            "- "
            f"`({row['n']},{row['u']}) h={row['h']}`: "
            f"`r0={row['r0']}`, `rDelta={row['rDelta']}`, "
            f"`green={row['green_witness']}`, `drop={row['new_min_drop_term']}`, "
            f"`transport={row['transport_drift_term']}`, "
            f"`margin={row['transport_corrected_margin']}`, `PsiDelta={row['Psi_delta_direct']}`, "
            f"`id_res={row['identity_residual']}`, "
            f"`transport_id_res={row['transport_identity_residual']}`"
        )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--max-h", type=int, default=12)
    parser.add_argument("--h-values", default="")
    parser.add_argument("--include-rows", default="")
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    include_rows = parse_row_filter(args.include_rows)
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(0, args.max_h + 1))

    rows = build_rows(
        cases_spec=args.cases,
        h_values=h_values,
        include_rows=include_rows,
    )
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(output_csv, rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows))
    print(f"rows_written={output_csv}")
    print(f"summary_written={output_md}")
    print(f"row_count={len(rows)}")


if __name__ == "__main__":
    main()
