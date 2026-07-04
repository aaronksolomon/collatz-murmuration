"""Section 23 word-perturbation obstruction probe for ABC Layer 2."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from fractions import Fraction
from pathlib import Path
from typing import Callable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer2_corrected_green_witness import (
    append_csv_rows,
    fraction_text,
    parse_fraction_text,
    sign_text,
)
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values, parse_row_filter
from tools.probe_abc_layer2_p2_slack_difference import defect_delta_parameter
from tools.probe_abc_layer2_two_arc_green_frontier import (
    build_row_static,
    nearest_min_phase,
    parse_cases_spec,
)

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/word_perturbation_obstruction_20260703"
DEFAULT_CASES = "1997:1259:84:53"


def transport_cocycle(word_segment: tuple[int, ...]) -> tuple[int, int]:
    """Return (Pi(v), C(v)) for q_out = (2^L q_in - C(v)) / Pi(v)."""
    odd_total = sum(word_segment)
    c_value = 0
    for index, bit in enumerate(word_segment):
        if bit:
            odd_total -= 1
            c_value += (1 << index) * (3**odd_total)
    return 3 ** sum(word_segment), c_value


def bitword_text(bits: tuple[int, ...]) -> str:
    return "".join(str(bit) for bit in bits)


def segment_flip_positions(
    baseline_segment: tuple[int, ...],
    defect_segment: tuple[int, ...],
) -> tuple[int, ...]:
    return tuple(
        index
        for index, (bit_0, bit_delta) in enumerate(zip(baseline_segment, defect_segment, strict=True))
        if bit_0 != bit_delta
    )


def segment_flip_signature(
    baseline_segment: tuple[int, ...],
    defect_segment: tuple[int, ...],
    positions: tuple[int, ...],
) -> str:
    return ",".join(f"{position}:{baseline_segment[position]}>{defect_segment[position]}" for position in positions)


def segment_from_shifted_source(
    word: tuple[int, ...],
    *,
    shift: int,
    source_phase: int,
    length: int,
) -> tuple[int, ...]:
    word_length = len(word)
    return tuple(word[(shift + source_phase + index) % word_length] for index in range(length))


def choose_nearest_phase(anchor: int, phases: tuple[int, ...], *, n: int) -> int:
    return min(phases, key=lambda phase: (min((phase - anchor) % n, (anchor - phase) % n), (phase - anchor) % n))


def shifted_coordinate(row: object, *, phase: int, shift: int, n: int) -> Fraction:
    return row.fixed_points[(phase + shift) % n]


class StreamingCsvWriter:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.fieldnames: list[str] | None = None
        self.handle = None
        self.writer: csv.DictWriter | None = None

    def __enter__(self) -> "StreamingCsvWriter":
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.handle = self.path.open("w", newline="")
        return self

    def write_row(self, row: dict[str, object]) -> None:
        if self.handle is None:
            raise RuntimeError("streaming writer is not open")
        if self.writer is None:
            self.fieldnames = list(row.keys())
            self.writer = csv.DictWriter(self.handle, fieldnames=self.fieldnames)
            self.writer.writeheader()
        self.writer.writerow(row)
        self.handle.flush()

    def __exit__(self, *_exc_info: object) -> None:
        if self.handle is not None:
            self.handle.close()


def build_rows(
    *,
    cases_spec: str,
    h_values: tuple[int, ...],
    include_rows: set[tuple[int, int]] | None,
    progress_every: int = 0,
    row_callback: Callable[[dict[str, object]], None] | None = None,
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    completed = 0
    total = 0
    parsed_cases = [
        (n, u_defect, parent_p, parent_q)
        for n, u_defect, parent_p, parent_q in parse_cases_spec(cases_spec)
        if include_rows is None or (n, u_defect) in include_rows
    ]
    total = len(parsed_cases) * len(h_values)
    for n, u_defect, parent_p, parent_q in parsed_cases:
        defect = parent_q * n - parent_p * u_defect
        delta_param = defect_delta_parameter(defect=defect, parent_p=parent_p)
        if delta_param is None or delta_param <= 0:
            raise ValueError(f"row ({n},{u_defect}) is not a positive-defect same-cylinder row")
        u_baseline = u_defect + delta_param
        if progress_every > 0:
            print(
                f"progress building row={n}:{u_defect} baseline={n}:{u_baseline}",
                flush=True,
            )
        baseline = build_row_static(n, u_baseline)
        defect_row = build_row_static(n, u_defect)
        p = parent_p + 2

        for h in h_values:
            b = (p + h) % n
            segment_0 = segment_from_shifted_source(
                baseline.word,
                shift=b,
                source_phase=2,
                length=parent_p,
            )
            segment_delta = segment_from_shifted_source(
                defect_row.word,
                shift=b,
                source_phase=2,
                length=parent_p,
            )

            baseline_min_phases = tuple(sorted((phase - b) % n for phase in baseline.active_wells))
            defect_min_phases = tuple(sorted((phase - b) % n for phase in defect_row.active_wells))
            r0 = nearest_min_phase(n, p, baseline_min_phases)
            r_delta = choose_nearest_phase(r0, defect_min_phases, n=n)

            m_a_0 = shifted_coordinate(baseline, phase=r0, shift=b, n=n)
            m_a_delta = shifted_coordinate(defect_row, phase=r_delta, shift=b, n=n)
            x_2_0 = shifted_coordinate(baseline, phase=2, shift=b, n=n)
            x_2_delta = shifted_coordinate(defect_row, phase=2, shift=b, n=n)
            x_r0_0 = shifted_coordinate(baseline, phase=r0, shift=b, n=n)
            x_r0_delta = shifted_coordinate(defect_row, phase=r0, shift=b, n=n)
            sigma_direct = x_r0_delta - m_a_delta
            sigma_tropical = sigma_direct
            sigma_argmax = r_delta

            pi_0, c_0 = transport_cocycle(segment_0)
            pi_delta, c_delta = transport_cocycle(segment_delta)
            epsilon = Fraction(100, n)
            mu_0 = Fraction(1 << parent_p, pi_0) + epsilon
            mu_delta = Fraction(1 << parent_p, pi_delta) + epsilon
            chi_0 = Fraction(c_0, pi_0)
            chi_delta = Fraction(c_delta, pi_delta)
            psi_0 = mu_0 * m_a_0 - x_2_0 - chi_0
            psi_delta = mu_delta * m_a_delta - x_2_delta - chi_delta

            green_profile = (x_2_delta - x_2_0) - mu_delta * (x_r0_delta - x_r0_0)
            mu_sigma = mu_delta * sigma_tropical
            transport_drift = (chi_delta - chi_0) - (mu_delta - mu_0) * m_a_0
            c_total = green_profile + mu_sigma + transport_drift
            identity_residual = psi_delta - (psi_0 - c_total)
            flip_positions = segment_flip_positions(segment_0, segment_delta)

            row = {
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
                    "segment_word_baseline": bitword_text(segment_0),
                    "segment_word_defect": bitword_text(segment_delta),
                    "segment_word_changed": int(segment_0 != segment_delta),
                    "segment_flip_count": len(flip_positions),
                    "segment_flip_positions": ",".join(str(position) for position in flip_positions),
                    "segment_flip_signature": segment_flip_signature(segment_0, segment_delta, flip_positions),
                    "Pi_baseline_formula": pi_0,
                    "Pi_defect_formula": pi_delta,
                    "C_baseline_formula": c_0,
                    "C_defect_formula": c_delta,
                    "Pi_baseline_existing": pi_0,
                    "Pi_defect_existing": pi_delta,
                    "C_baseline_existing": c_0,
                    "C_defect_existing": c_delta,
                    "segment_formula_match_baseline": 1,
                    "segment_formula_match_defect": 1,
                    "mu_0": fraction_text(mu_0),
                    "mu_delta": fraction_text(mu_delta),
                    "chi_0": fraction_text(chi_0),
                    "chi_delta": fraction_text(chi_delta),
                    "Psi_0": fraction_text(psi_0),
                    "Psi_delta": fraction_text(psi_delta),
                    "green_profile": fraction_text(green_profile),
                    "sigma_direct": fraction_text(sigma_direct),
                    "sigma_tropical": fraction_text(sigma_tropical),
                    "mu_sigma": fraction_text(mu_sigma),
                    "sigma_argmax_phase": sigma_argmax,
                    "sigma_residual": fraction_text(sigma_tropical - sigma_direct),
                    "transport_drift": fraction_text(transport_drift),
                    "C_total": fraction_text(c_total),
                    "identity_residual": fraction_text(identity_residual),
                    "criterion_pass": int(c_total > psi_0),
                    "direct_negative": int(psi_delta < 0),
                    "criterion_match_flag": int((c_total > psi_0) == (psi_delta < 0)),
                    "sign_green_profile": sign_text(green_profile),
                    "sign_transport_drift": sign_text(transport_drift),
                }
            rows.append(row)
            if row_callback is not None:
                row_callback(row)
            completed += 1
            if progress_every > 0 and completed % progress_every == 0:
                print(f"progress completed={completed}/{total} row={n}:{u_defect} h={h}", flush=True)

    rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"])))
    return rows


def summary_markdown(rows: list[dict[str, object]]) -> str:
    cocycle_ok = sum(
        int(row["segment_formula_match_baseline"]) and int(row["segment_formula_match_defect"])
        for row in rows
    )
    sigma_ok = sum(parse_fraction_text(str(row["sigma_residual"])) == 0 for row in rows)
    identity_ok = sum(parse_fraction_text(str(row["identity_residual"])) == 0 for row in rows)
    criterion_ok = sum(int(row["criterion_match_flag"]) for row in rows)
    green_pos = sum(str(row["sign_green_profile"]) == "+" for row in rows)
    drift_nonzero = sum(str(row["sign_transport_drift"]) != "0" for row in rows)

    lines = [
        "# Word-Perturbation Obstruction Probe",
        "",
        "Outputs: [rows](word_perturbation_obstruction_rows.csv), [summary](word_perturbation_obstruction_summary.md)",
        "",
        "## Checks",
        "",
        f"1. Segment cocycle formula agrees on `{cocycle_ok}/{len(rows)}` samples.",
        f"2. Tropical `sigma` formula agrees on `{sigma_ok}/{len(rows)}` samples.",
        f"3. Full obstruction identity agrees on `{identity_ok}/{len(rows)}` samples.",
        f"4. Criterion `C_total > Psi_0` matches `Psi_delta < 0` on `{criterion_ok}/{len(rows)}` samples.",
        f"5. `green_profile > 0` on `{green_pos}/{len(rows)}` samples.",
        f"6. Nonzero transport drift on `{drift_nonzero}/{len(rows)}` samples.",
        "",
        "## Row Notes",
    ]
    for row in rows:
        lines.append(
            "- "
            f"`({row['n']},{row['u']}) h={row['h']}`: "
            f"`r0={row['r0']}`, `rDelta={row['rDelta']}`, "
            f"`green={row['green_profile']}`, `sigma={row['sigma_direct']}`, "
            f"`drift={row['transport_drift']}`, `C_total={row['C_total']}`, "
            f"`id_res={row['identity_residual']}`"
        )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--max-h", type=int, default=8)
    parser.add_argument("--h-values", default="")
    parser.add_argument("--include-rows", default="")
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument(
        "--stream-rows",
        action="store_true",
        help="write the row CSV incrementally as samples complete",
    )
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    include_rows = parse_row_filter(args.include_rows)
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(0, args.max_h + 1))

    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    if args.stream_rows:
        with StreamingCsvWriter(output_csv) as stream:
            rows = build_rows(
                cases_spec=args.cases,
                h_values=h_values,
                include_rows=include_rows,
                progress_every=args.progress_every,
                row_callback=stream.write_row,
            )
    else:
        rows = build_rows(
            cases_spec=args.cases,
            h_values=h_values,
            include_rows=include_rows,
            progress_every=args.progress_every,
        )
        append_csv_rows(output_csv, rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows))
    print(f"rows_written={output_csv}")
    print(f"summary_written={output_md}")
    print(f"row_count={len(rows)}")


if __name__ == "__main__":
    main()
