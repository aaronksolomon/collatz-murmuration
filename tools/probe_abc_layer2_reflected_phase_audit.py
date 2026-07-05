"""Reflected-phase and interval-cocycle audit for ABC Layer 2."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from math import log
from pathlib import Path
from typing import Callable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_ab_sturmian_layer import DEFAULT_CENTERED_GATE
from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows, fraction_text, parse_fraction_text
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values, parse_row_filter
from tools.probe_abc_layer2_p2_slack_difference import defect_delta_parameter
from tools.probe_abc_layer2_two_arc_green_frontier import (
    build_row_static,
    interval_ones,
    interval_product,
    parse_cases_spec,
    prefix_ones,
    shifted_word,
    transport_to_target,
)

DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/reflected_phase_audit_20260704")
DEFAULT_CASES = "1997:1259:84:53"
ALPHA = log(2, 3)


def sign_int(value: Fraction) -> int:
    if value > 0:
        return 1
    if value < 0:
        return -1
    return 0


def approx_text(value: Fraction | float) -> str:
    return f"{float(value):.12g}"


def discrepancy(*, prefix: tuple[int, ...], n: int, start: int, stop: int) -> float:
    length = (stop - start) % n
    ones = interval_ones(prefix, n=n, start=start, stop=stop)
    return ones - ALPHA * length


def tie_set_text(values: tuple[int, ...]) -> str:
    return ",".join(str(value) for value in values)


def modal_kappa(rows: list[dict[str, object]]) -> int:
    counts = Counter(int(row["kappa_from_rDelta"]) for row in rows)
    return max(counts.items(), key=lambda item: (item[1], -item[0]))[0]


class StreamingCsvWriter:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.handle = None
        self.writer = None

    def __enter__(self) -> "StreamingCsvWriter":
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.handle = self.path.open("w", newline="")
        return self

    def write_rows(self, rows: list[dict[str, object]]) -> None:
        if not rows:
            return
        if self.handle is None:
            raise RuntimeError("streaming writer is not open")
        if self.writer is None:
            import csv

            self.writer = csv.DictWriter(self.handle, fieldnames=list(rows[0].keys()))
            self.writer.writeheader()
        self.writer.writerows(rows)
        self.handle.flush()

    def __exit__(self, *_exc_info: object) -> None:
        if self.handle is not None:
            self.handle.close()


def build_case_rows(
    *,
    case: tuple[int, int, int, int],
    h_values: tuple[int, ...],
    competitor_phases: tuple[int, ...] | None = None,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    n, u_defect, parent_p, parent_q = case
    sample_group: list[dict[str, object]] = []
    defect = parent_q * n - parent_p * u_defect
    delta_param = defect_delta_parameter(defect=defect, parent_p=parent_p)
    if delta_param is None or delta_param <= 0:
        raise ValueError(f"row ({n},{u_defect}) is not a positive-defect same-cylinder row")

    u_baseline = u_defect + delta_param
    baseline = build_row_static(n, u_baseline)
    defect_row = build_row_static(n, u_defect)
    p = parent_p + 2
    a_delta = Fraction(3 ** (u_defect - delta_param), 1 << n)

    for h in h_values:
        b = (p + h) % n
        baseline_bits = shifted_word(baseline.word, shift=b)
        defect_bits = shifted_word(defect_row.word, shift=b)
        defect_prefix = prefix_ones(defect_bits)

        baseline_values = tuple(baseline.fixed_points[(phase + b) % n] for phase in range(n))
        defect_values = tuple(defect_row.fixed_points[(phase + b) % n] for phase in range(n))
        m_a_0 = min(baseline_values)
        min_phases_0 = tuple(phase for phase, value in enumerate(baseline_values) if value == m_a_0)
        m_a_delta = min(defect_values)
        min_phases_delta = tuple(phase for phase, value in enumerate(defect_values) if value == m_a_delta)

        r0 = min(min_phases_0, key=lambda phase: (min((phase - p) % n, (p - phase) % n), (phase - p) % n))
        r_delta = min(
            min_phases_delta,
            key=lambda phase: (min((phase - r0) % n, (r0 - phase) % n), (phase - r0) % n),
        )

        coeff_0, offset_0 = transport_to_target(baseline_bits, source_phase=2, target_phase=p)
        coeff_delta, offset_delta = transport_to_target(defect_bits, source_phase=2, target_phase=p)
        if coeff_0.denominator != (1 << parent_p) or coeff_delta.denominator != (1 << parent_p):
            raise ValueError("unexpected denominator in parent transport")

        pi_0 = coeff_0.numerator
        pi_delta = coeff_delta.numerator
        c_0 = offset_0 * (1 << parent_p)
        c_delta = offset_delta * (1 << parent_p)
        if c_0.denominator != 1 or c_delta.denominator != 1:
            raise ValueError("unexpected non-integral transport offset")

        epsilon = Fraction(DEFAULT_CENTERED_GATE, n)
        mu_0 = Fraction(1 << parent_p, pi_0) + epsilon
        mu_delta = Fraction(1 << parent_p, pi_delta) + epsilon
        chi_0 = Fraction(int(c_0), pi_0)
        chi_delta = Fraction(int(c_delta), pi_delta)
        psi_0 = mu_0 * m_a_0 - baseline_values[2] - chi_0
        z_2 = defect_values[2] - baseline_values[2]
        x_r0_delta = defect_values[r0]
        sigma_delta = x_r0_delta - defect_values[r_delta]
        transport_drift = (chi_delta - chi_0) - (mu_delta - mu_0) * m_a_0

        sample_group.append(
            {
                "n": n,
                "u": u_defect,
                "baseline_u": u_baseline,
                "parent_P": parent_p,
                "parent_Q": parent_q,
                "Delta": delta_param,
                "h": h,
                "p": p,
                "b": b,
                "r0": r0,
                "rDelta": r_delta,
                "m_A_0": m_a_0,
                "m_A_delta": m_a_delta,
                "baseline_values": baseline_values,
                "defect_values": defect_values,
                "baseline_bits": baseline_bits,
                "defect_bits": defect_bits,
                "defect_prefix": defect_prefix,
                "A_Delta": a_delta,
                "mu_0": mu_0,
                "mu_delta": mu_delta,
                "Psi_0": psi_0,
                "z_2": z_2,
                "sigma_delta": sigma_delta,
                "transport_drift": transport_drift,
                "Pi_baseline": pi_0,
                "Pi_defect": pi_delta,
                "C_baseline": int(c_0),
                "C_defect": int(c_delta),
                "segment_word_baseline": "".join(str(bit) for bit in baseline_bits[2 : 2 + parent_p]),
                "segment_word_defect": "".join(str(bit) for bit in defect_bits[2 : 2 + parent_p]),
                "kappa_from_rDelta": (r_delta - p + h) % n,
                "segment_word_changed": int(
                    baseline_bits[2 : 2 + parent_p] != defect_bits[2 : 2 + parent_p]
                ),
            }
        )

    sample_rows: list[dict[str, object]] = []
    competitor_rows: list[dict[str, object]] = []
    kappa = modal_kappa(sample_group)
    for item in sorted(sample_group, key=lambda row: int(row["h"])):
            n = int(item["n"])
            h = int(item["h"])
            p = int(item["p"])
            s_h = (p + kappa - h) % n
            baseline_values = item["baseline_values"]
            defect_values = item["defect_values"]
            defect_prefix = item["defect_prefix"]
            mu_delta = item["mu_delta"]
            psi_0 = item["Psi_0"]
            z_2 = item["z_2"]
            m_a_0 = item["m_A_0"]
            min_defect_value = min(defect_values)

            z_values = tuple(defect - base for defect, base in zip(defect_values, baseline_values, strict=True))
            g0_values = tuple(base - m_a_0 for base in baseline_values)
            z_r0 = z_values[int(item["r0"])]
            s_values = tuple(z_r0 - z_values[phase] - g0_values[phase] for phase in range(n))
            s_h_value = s_values[s_h]
            argmax_value = max(s_values)
            argmax_ties = tuple(phase for phase, value in enumerate(s_values) if value == argmax_value)
            min_ties = tuple(phase for phase, value in enumerate(defect_values) if value == defect_values[s_h])

            r_p_to_sh = interval_product(defect_prefix, n=n, start=p, stop=s_h)
            r_sh_to_p = interval_product(defect_prefix, n=n, start=s_h, stop=p)
            r_2_to_sh = interval_product(defect_prefix, n=n, start=2, stop=s_h)
            b_h = mu_delta * r_2_to_sh
            good_sign = int(item["A_Delta"] < b_h < 1)
            d_p_to_sh = discrepancy(prefix=defect_prefix, n=n, start=p, stop=s_h)
            d_sh_to_p = discrepancy(prefix=defect_prefix, n=n, start=s_h, stop=p)
            z_sh = z_values[s_h]
            g0_sh = g0_values[s_h]
            reflected_witness_lhs = z_2 - mu_delta * z_sh + item["transport_drift"]
            reflected_witness_rhs = psi_0 + mu_delta * g0_sh
            reflected_witness_margin = reflected_witness_lhs - reflected_witness_rhs
            reflected_witness_pass = int(reflected_witness_margin > 0)

            sample_rows.append(
                {
                    "n": item["n"],
                    "u": item["u"],
                    "baseline_u": item["baseline_u"],
                    "parent_P": item["parent_P"],
                    "parent_Q": item["parent_Q"],
                    "Delta": item["Delta"],
                    "h": h,
                    "p": p,
                    "b": item["b"],
                    "kappa": kappa,
                    "s_h": s_h,
                    "r0": item["r0"],
                    "rDelta": item["rDelta"],
                    "reflected_ok": int(int(item["rDelta"]) == s_h),
                    "s_h_is_argmax": int(s_h in argmax_ties),
                    "s_h_is_unique_argmax": int(argmax_ties == (s_h,)),
                    "argmax_tie_count": len(argmax_ties),
                    "argmax_tie_set": tie_set_text(argmax_ties),
                    "min_tie_count": len(min_ties),
                    "min_tie_set": tie_set_text(min_ties),
                    "S_s_h": fraction_text(s_h_value),
                    "S_argmax": fraction_text(argmax_value),
                    "S_gap_to_argmax": fraction_text(argmax_value - s_h_value),
                    "A_Delta": fraction_text(item["A_Delta"]),
                    "mu_delta": fraction_text(mu_delta),
                    "B_h": fraction_text(b_h),
                    "good_sign_regime": good_sign,
                    "R_p_to_s_h": fraction_text(r_p_to_sh),
                    "R_s_h_to_p": fraction_text(r_sh_to_p),
                    "D_p_to_s_h": approx_text(d_p_to_sh),
                    "D_s_h_to_p": approx_text(d_sh_to_p),
                    "Psi_0": fraction_text(psi_0),
                    "g0_s_h": fraction_text(g0_sh),
                    "z_2": fraction_text(z_2),
                    "z_s_h": fraction_text(z_sh),
                    "transport_drift": fraction_text(item["transport_drift"]),
                    "abs_transport_drift": approx_text(abs(item["transport_drift"])),
                    "reflected_witness_lhs": fraction_text(reflected_witness_lhs),
                    "reflected_witness_rhs": fraction_text(reflected_witness_rhs),
                    "reflected_witness_margin": fraction_text(reflected_witness_margin),
                    "reflected_witness_pass": reflected_witness_pass,
                    "Pi_baseline": item["Pi_baseline"],
                    "Pi_defect": item["Pi_defect"],
                    "C_baseline": item["C_baseline"],
                    "C_defect": item["C_defect"],
                    "segment_word_baseline": item["segment_word_baseline"],
                    "segment_word_defect": item["segment_word_defect"],
                    "segment_word_changed": item["segment_word_changed"],
                }
            )

            phases = range(n) if competitor_phases is None else competitor_phases
            for s in phases:
                r_i = interval_product(defect_prefix, n=n, start=s_h, stop=s)
                r_ic = interval_product(defect_prefix, n=n, start=s, stop=s_h)
                _coeff_i, c_i = transport_to_target(item["defect_bits"], source_phase=s_h, target_phase=s)
                _coeff_ic, c_ic = transport_to_target(item["defect_bits"], source_phase=s, target_phase=s_h)
                lambda_s = (1 - r_ic) * c_i - (1 - r_i) * c_ic
                theta_i = None if r_i == 1 else c_i / (1 - r_i)
                theta_ic = None if r_ic == 1 else c_ic / (1 - r_ic)
                profile_gap = defect_values[s] - defect_values[s_h]
                s_gap = s_h_value - s_values[s]
                competitor_rows.append(
                    {
                        "n": item["n"],
                        "u": item["u"],
                        "h": h,
                        "p": p,
                        "kappa": kappa,
                        "s_h": s_h,
                        "s": s,
                        "R_I": fraction_text(r_i),
                        "R_Ic": fraction_text(r_ic),
                        "D_I": approx_text(discrepancy(prefix=defect_prefix, n=n, start=s_h, stop=s)),
                        "D_Ic": approx_text(discrepancy(prefix=defect_prefix, n=n, start=s, stop=s_h)),
                        "C_I": fraction_text(c_i),
                        "C_Ic": fraction_text(c_ic),
                        "Theta_I": "" if theta_i is None else fraction_text(theta_i),
                        "Theta_Ic": "" if theta_ic is None else fraction_text(theta_ic),
                        "Lambda": fraction_text(lambda_s),
                        "profile_gap": fraction_text(profile_gap),
                        "S_gap": fraction_text(s_gap),
                        "lambda_matches_gap": int(sign_int(lambda_s) == sign_int(profile_gap)),
                        "s_gap_matches_gap": int(s_gap == profile_gap),
                        "is_local_minimum_s": int(defect_values[s] == min_defect_value),
                        "is_argmin_tie": int(defect_values[s] == defect_values[s_h]),
                    }
                )

    sample_rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"])))
    competitor_rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"]), int(row["s"])))
    return sample_rows, competitor_rows


def build_rows(
    *,
    cases_spec: str,
    h_values: tuple[int, ...],
    include_rows: set[tuple[int, int]] | None,
    progress_every: int = 0,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    sample_rows: list[dict[str, object]] = []
    competitor_rows: list[dict[str, object]] = []
    cases = [
        case
        for case in parse_cases_spec(cases_spec)
        if include_rows is None or (case[0], case[1]) in include_rows
    ]
    completed = 0
    total = len(cases) * len(h_values)
    for case in cases:
        case_samples, case_competitors = build_case_rows(case=case, h_values=h_values)
        sample_rows.extend(case_samples)
        competitor_rows.extend(case_competitors)
        completed += len(h_values)
        if progress_every > 0 and completed % progress_every == 0:
            print(f"progress completed={completed}/{total} row={case[0]}:{case[1]}", flush=True)
    sample_rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"])))
    competitor_rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"]), int(row["s"])))
    return sample_rows, competitor_rows


def filter_rows(
    rows: list[dict[str, object]],
    predicate: Callable[[dict[str, object]], bool],
) -> list[dict[str, object]]:
    return [row for row in rows if predicate(row)]


def summary_markdown(
    sample_rows: list[dict[str, object]],
    competitor_rows: list[dict[str, object]],
    *,
    output_prefix: Path,
) -> str:
    reflected_hits = sum(int(row["reflected_ok"]) for row in sample_rows)
    argmax_hits = sum(int(row["s_h_is_argmax"]) for row in sample_rows)
    unique_hits = sum(int(row["s_h_is_unique_argmax"]) for row in sample_rows)
    good_sign_hits = sum(int(row["good_sign_regime"]) for row in sample_rows)
    witness_hits = sum(int(row["reflected_witness_pass"]) for row in sample_rows)
    lambda_hits = sum(int(row["lambda_matches_gap"]) for row in competitor_rows)
    s_gap_hits = sum(int(row["s_gap_matches_gap"]) for row in competitor_rows)

    by_row: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
    for row in sample_rows:
        by_row[(int(row["n"]), int(row["u"]))].append(row)

    lines = [
        "# Reflected Phase Audit",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        f"Competitors: [{output_prefix.name}_competitors.csv]({output_prefix.name}_competitors.csv)",
        (
            f"Reflected failures: [{output_prefix.name}_reflected_phase_failures.csv]"
            f"({output_prefix.name}_reflected_phase_failures.csv)"
        ),
        f"Tie cases: [{output_prefix.name}_reflected_tie_cases.csv]({output_prefix.name}_reflected_tie_cases.csv)",
        (
            f"Good-sign failures: [{output_prefix.name}_good_sign_failures.csv]"
            f"({output_prefix.name}_good_sign_failures.csv)"
        ),
        f"Witness failures: [{output_prefix.name}_witness_failures.csv]({output_prefix.name}_witness_failures.csv)",
        f"Drift ranking: [{output_prefix.name}_drift_spikes.csv]({output_prefix.name}_drift_spikes.csv)",
        "",
        "## Panel Summary",
        "",
        f"- reflected equality `rDelta == s_h`: `{reflected_hits}/{len(sample_rows)}`",
        f"- reflected phase is an `S` argmax: `{argmax_hits}/{len(sample_rows)}`",
        f"- reflected phase is a unique `S` argmax: `{unique_hits}/{len(sample_rows)}`",
        f"- good-sign regime `A_Delta < B_h < 1`: `{good_sign_hits}/{len(sample_rows)}`",
        f"- reflected witness inequality passes: `{witness_hits}/{len(sample_rows)}`",
        f"- competitor sign check `sign(Lambda) == sign(profile_gap)`: `{lambda_hits}/{len(competitor_rows)}`",
        f"- switch/profile identity `S(s_h)-S(s) = profile_gap`: `{s_gap_hits}/{len(competitor_rows)}`",
        "",
        "## Row Notes",
        "",
    ]
    for (n, u), items in sorted(by_row.items()):
        items.sort(key=lambda row: int(row["h"]))
        kappas = sorted({int(row["kappa"]) for row in items})
        reflected_fail_h = [int(row["h"]) for row in items if int(row["reflected_ok"]) == 0]
        argmax_fail_h = [int(row["h"]) for row in items if int(row["s_h_is_argmax"]) == 0]
        witness_fail_h = [int(row["h"]) for row in items if int(row["reflected_witness_pass"]) == 0]
        lines.append(
            "- "
            f"`({n},{u})`: `kappa` `{kappas}`, "
            f"reflected fails `{reflected_fail_h}`, "
            f"argmax fails `{argmax_fail_h}`, witness fails `{witness_fail_h}`"
        )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--max-h", type=int, default=8)
    parser.add_argument("--h-values", default="")
    parser.add_argument(
        "--competitor-phase-limit",
        type=int,
        default=0,
        help="if positive, only audit phases `0..limit-1` for small exploratory runs",
    )
    parser.add_argument("--include-rows", default="")
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    include_rows = parse_row_filter(args.include_rows)
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(args.max_h + 1))

    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    competitor_csv = args.output_prefix.parent / f"{args.output_prefix.name}_competitors.csv"
    reflected_failures_csv = args.output_prefix.parent / f"{args.output_prefix.name}_reflected_phase_failures.csv"
    tie_cases_csv = args.output_prefix.parent / f"{args.output_prefix.name}_reflected_tie_cases.csv"
    good_sign_failures_csv = args.output_prefix.parent / f"{args.output_prefix.name}_good_sign_failures.csv"
    witness_failures_csv = args.output_prefix.parent / f"{args.output_prefix.name}_witness_failures.csv"
    drift_spikes_csv = args.output_prefix.parent / f"{args.output_prefix.name}_drift_spikes.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    sample_rows: list[dict[str, object]] = []
    competitor_rows: list[dict[str, object]] = []
    cases = [
        case
        for case in parse_cases_spec(args.cases)
        if include_rows is None or (case[0], case[1]) in include_rows
    ]
    total = len(cases)
    competitor_phases = None
    if args.competitor_phase_limit > 0:
        competitor_phases = tuple(range(args.competitor_phase_limit))

    with (
        StreamingCsvWriter(output_csv) as sample_writer,
        StreamingCsvWriter(competitor_csv) as competitor_writer,
        StreamingCsvWriter(reflected_failures_csv) as reflected_writer,
        StreamingCsvWriter(tie_cases_csv) as tie_writer,
        StreamingCsvWriter(good_sign_failures_csv) as good_sign_writer,
        StreamingCsvWriter(witness_failures_csv) as witness_writer,
    ):
        for index, case in enumerate(cases, start=1):
            print(
                f"starting case={case[0]}:{case[1]} index={index}/{total} "
                f"h_count={len(h_values)} competitor_limit={args.competitor_phase_limit or 'all'}",
                flush=True,
            )
            case_samples, case_competitors = build_case_rows(
                case=case,
                h_values=h_values,
                competitor_phases=competitor_phases,
            )
            sample_rows.extend(case_samples)
            competitor_rows.extend(case_competitors)
            sample_writer.write_rows(case_samples)
            competitor_writer.write_rows(case_competitors)
            reflected_writer.write_rows(
                filter_rows(
                    case_samples,
                    lambda row: int(row["reflected_ok"]) == 0 or int(row["s_h_is_argmax"]) == 0,
                )
            )
            tie_writer.write_rows(
                filter_rows(
                    case_samples,
                    lambda row: int(row["s_h_is_argmax"]) == 1 and int(row["s_h_is_unique_argmax"]) == 0,
                )
            )
            good_sign_writer.write_rows(
                filter_rows(case_samples, lambda row: int(row["good_sign_regime"]) == 0)
            )
            witness_writer.write_rows(
                filter_rows(case_samples, lambda row: int(row["reflected_witness_pass"]) == 0)
            )
            print(
                f"streamed case={case[0]}:{case[1]} index={index}/{total} "
                f"samples={len(case_samples)} competitors={len(case_competitors)}",
                flush=True,
            )
            if args.progress_every > 0 and index % args.progress_every == 0:
                print(f"progress cases_completed={index}/{total}", flush=True)

    drift_rows = sorted(
        sample_rows,
        key=lambda row: abs(parse_fraction_text(str(row["transport_drift"]))),
        reverse=True,
    )
    append_csv_rows(drift_spikes_csv, drift_rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(sample_rows, competitor_rows, output_prefix=args.output_prefix))

    print(f"rows_written={output_csv}")
    print(f"competitors_written={competitor_csv}")
    print(f"summary_written={output_md}")
    print(f"sample_count={len(sample_rows)}")
    print(f"competitor_count={len(competitor_rows)}")


if __name__ == "__main__":
    main()
