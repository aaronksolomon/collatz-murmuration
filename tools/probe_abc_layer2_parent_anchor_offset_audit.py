"""Targeted parent-anchor offset audit for section 20 Green-kernel diagnostics."""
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

from tools.probe_ab_sturmian_layer import DEFAULT_CENTERED_GATE, build_transport_table_to_entrance
from tools.probe_abc_layer2_active_channel_failure_audit import (
    build_entrance_context,
    candidate_interval_audit,
    phase_thresholds,
)
from tools.probe_abc_layer2_p1_endpoint_spectrum import build_row_static, parse_h_values, parse_row_filter

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/parent_anchor_offset_audit_20260703"
DEFAULT_CASES = (
    "149:94:84:53,"
    "485:306:84:53,"
    "1539:971:1054:665,"
    "4701:2966:1054:665,"
    "1997:1259:84:53,"
    "3929:2477:84:53,"
    "7205:4545:84:53"
)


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


def sign_text(value: Fraction) -> str:
    if value > 0:
        return "+"
    if value < 0:
        return "-"
    return "0"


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


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def build_rows(
    *,
    cases_spec: str,
    h_values: tuple[int, ...],
    include_rows: set[tuple[int, int]] | None,
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for n, u, parent_p, parent_q in parse_cases_spec(cases_spec):
        if include_rows is not None and (n, u) not in include_rows:
            continue
        row_static = build_row_static(n, u)
        word = row_static.word
        m_a = row_static.floor_coordinate
        fixed_points = row_static.fixed_points
        epsilon = Fraction(DEFAULT_CENTERED_GATE, n)
        phase_p = parent_p + 2
        phase_t = 2
        defect = parent_q * n - parent_p * u
        threshold_pairs = phase_thresholds(fixed_points, ab_floor=m_a, epsilon=epsilon)

        direct_segment = build_transport_table_to_entrance(word, entrance=phase_p)[phase_t]
        pi_star_direct = direct_segment.pow3_odd
        c_star_direct = direct_segment.offset
        if direct_segment.ell != parent_p:
            raise ValueError(
                f"unexpected segment length for row ({n},{u}): got ell={direct_segment.ell}, expected P={parent_p}"
            )

        for h in h_values:
            entrance_b = (phase_p + h) % n
            transports = build_transport_table_to_entrance(word, entrance=entrance_b)
            p_entry = transports[phase_p]
            t_entry = transports[phase_t]

            pi_star_from_ratio = t_entry.pow3_odd // p_entry.pow3_odd
            if t_entry.pow3_odd % p_entry.pow3_odd != 0:
                raise ValueError(f"Pi ratio not integral for row ({n},{u}) h={h}")

            c_raw = t_entry.offset - (1 << parent_p) * p_entry.offset
            c_segment_is_integer = (c_raw % p_entry.pow3_odd) == 0
            c_segment: Fraction | None = None
            if c_segment_is_integer:
                c_segment = Fraction(c_raw, p_entry.pow3_odd)

            q_p_cap = Fraction(p_entry.pow3_odd * m_a + p_entry.offset, p_entry.pow2_ell)
            q2_direct = Fraction(t_entry.pow2_ell * q_p_cap - t_entry.offset, t_entry.pow3_odd)
            psi_direct = q2_direct - fixed_points[phase_t] + epsilon * m_a

            psi_formula_segment = (
                Fraction(1 << parent_p, pi_star_from_ratio) * m_a
                - fixed_points[phase_t]
                - Fraction(c_segment if c_segment is not None else c_raw, pi_star_from_ratio)
                + epsilon * m_a
            )
            psi_formula_raw = (
                Fraction(1 << parent_p, pi_star_from_ratio) * m_a
                - fixed_points[phase_t]
                - Fraction(c_raw, pi_star_from_ratio)
                + epsilon * m_a
            )

            entrance_context = build_entrance_context(
                word=word,
                entrance=entrance_b,
                floor_coordinate=m_a,
                threshold_pairs=threshold_pairs,
            )
            audit = candidate_interval_audit(
                phase_p=phase_p,
                comparison_t=phase_t,
                entrance_context=entrance_context,
            )

            rows.append(
                {
                    "n": n,
                    "u": u,
                    "parent_P": parent_p,
                    "parent_Q": parent_q,
                    "delta": defect,
                    "h": h,
                    "p": phase_p,
                    "b": entrance_b,
                    "c_2": t_entry.offset,
                    "c_p": p_entry.offset,
                    "Pi_2": t_entry.pow3_odd,
                    "Pi_p": p_entry.pow3_odd,
                    "ell_2": t_entry.ell,
                    "ell_p": p_entry.ell,
                    "Pi_star_from_ratio": pi_star_from_ratio,
                    "C_raw": c_raw,
                    "C_segment_num": c_raw,
                    "C_segment_den": p_entry.pow3_odd,
                    "C_segment_is_integer": int(c_segment_is_integer),
                    "C_segment": "" if c_segment is None else fraction_text(c_segment),
                    "Pi_star_direct": pi_star_direct,
                    "C_star_direct": c_star_direct,
                    "Pi_star_match_flag": int(pi_star_from_ratio == pi_star_direct),
                    "C_segment_match_flag": int(c_segment == c_star_direct) if c_segment is not None else 0,
                    "m_A": fraction_text(m_a),
                    "x_2": fraction_text(fixed_points[phase_t]),
                    "epsilon": fraction_text(epsilon),
                    "Q_p_cap": fraction_text(q_p_cap),
                    "q_2_Q_p_cap": fraction_text(q2_direct),
                    "Psi_direct": fraction_text(psi_direct),
                    "Psi_formula_segment": fraction_text(psi_formula_segment),
                    "Psi_formula_raw": fraction_text(psi_formula_raw),
                    "err_segment": fraction_text(psi_formula_segment - psi_direct),
                    "err_raw": fraction_text(psi_formula_raw - psi_direct),
                    "alpha_minus_beta": audit["alpha_minus_beta"],
                    "PhiZ_direct": audit["phi_z"],
                    "sign_Psi_direct": sign_text(psi_direct),
                    "sign_Psi_formula_segment": sign_text(psi_formula_segment),
                    "sign_Psi_formula_raw": sign_text(psi_formula_raw),
                }
            )
    rows.sort(key=lambda row: (int(row["parent_P"]), int(row["delta"]), int(row["n"]), int(row["h"])))
    return rows


def summary_markdown(rows: list[dict[str, object]]) -> str:
    by_row: dict[tuple[int, int], list[dict[str, object]]] = {}
    for row in rows:
        by_row.setdefault((int(row["n"]), int(row["u"])), []).append(row)

    c_integral_all = all(int(row["C_segment_is_integer"]) == 1 for row in rows)
    c_constant_all = True
    direct_match_all = True
    segment_exact_sample_count = 0
    raw_exact_sample_count = 0
    segment_exact_count = 0
    raw_exact_count = 0
    segment_sign_change_count = 0
    raw_sign_change_count = 0
    raw_first_mismatch_h_values: list[int] = []

    row_lines: list[str] = []
    for (n, u), items in sorted(by_row.items()):
        items.sort(key=lambda item: int(item["h"]))
        c_values = {str(item["C_segment"]) for item in items}
        direct_flags = {int(item["C_segment_match_flag"]) for item in items}
        if len(c_values) != 1:
            c_constant_all = False
        if direct_flags != {1}:
            direct_match_all = False

        err_segment_values = [parse_fraction_text(str(item["err_segment"])) for item in items]
        err_raw_values = [parse_fraction_text(str(item["err_raw"])) for item in items]
        segment_exact_sample_count += sum(value == 0 for value in err_segment_values)
        raw_exact_sample_count += sum(value == 0 for value in err_raw_values)
        if all(value == 0 for value in err_segment_values):
            segment_exact_count += 1
        if all(value == 0 for value in err_raw_values):
            raw_exact_count += 1

        sign_direct = [str(item["sign_Psi_direct"]) for item in items]
        sign_segment = [str(item["sign_Psi_formula_segment"]) for item in items]
        sign_raw = [str(item["sign_Psi_formula_raw"]) for item in items]
        if sign_direct != sign_segment:
            segment_sign_change_count += 1
        if sign_direct != sign_raw:
            raw_sign_change_count += 1
        first_raw_mismatch = next(
            (int(item["h"]) for item, err in zip(items, err_raw_values, strict=True) if err != 0),
            None,
        )
        if first_raw_mismatch is not None:
            raw_first_mismatch_h_values.append(first_raw_mismatch)

        row_lines.append(
            "- "
            f"`({n},{u})`: `C_segment` values `{sorted(c_values)[:3]}`, "
            f"`Pi*` match `{items[0]['Pi_star_match_flag']}`, "
            f"`C_segment=C*_direct` all-h `{1 if direct_flags == {1} else 0}`, "
            f"`first raw mismatch h` `{first_raw_mismatch}`, "
            f"`err_segment(h=0)` `{items[0]['err_segment']}`, "
            f"`err_raw(h=0)` `{items[0]['err_raw']}`"
        )

    raw_first_mismatch_summary = (
        "   The first nontrivial mismatch is uniformly at `h=1`, where `Pi_p=3` already forces "
        "`C_raw / Pi_* != C_segment / Pi_*`."
        if raw_first_mismatch_h_values
        and len(set(raw_first_mismatch_h_values)) == 1
        and raw_first_mismatch_h_values[0] == 1
        else "   Raw mismatch onset varies across the sampled panel."
    )

    lines = [
        "# Parent-Anchor Offset Audit",
        "",
        "This audit checks which additive offset object reproduces the parent-anchor clearance `Psi`.",
        "",
        "Outputs: [rows](parent_anchor_offset_audit_rows.csv), [summary](parent_anchor_offset_audit_summary.md)",
        "",
        "## Answers",
        "",
        "1. Is `C_segment` integral for all sampled rows/h?",
        f"   {'Yes.' if c_integral_all else 'No.'}",
        "",
        "2. Is `C_segment` constant across `h` for fixed row/parent?",
        f"   {'Yes on the sampled panel.' if c_constant_all else 'No on the sampled panel.'}",
        "",
        "3. Does `C_segment` match the independently computed pure segment `2 -> p` constant?",
        f"   {'Yes on the sampled panel.' if direct_match_all else 'No on the sampled panel.'}",
        "",
        "4. Which formula reproduces `Psi_direct`: segment or raw?",
        (
            f"   Segment reproduces `Psi_direct` on `{segment_exact_sample_count}/{len(rows)}` samples "
            f"and `{segment_exact_count}/{len(by_row)}` sampled rows. "
            f"Raw reproduces it on `{raw_exact_sample_count}/{len(rows)}` samples "
            f"and `{raw_exact_count}/{len(by_row)}` sampled rows."
        ),
        raw_first_mismatch_summary,
        "",
        "5. Was the previous Green/two-arc diagnostic using `C_raw`, `C_segment`, or an `h`-scaled effective offset?",
        (
            "   The previous two-arc probe used the direct pure-segment constant from the `2 -> p` transport, "
            "i.e. the `C_segment` / `C*_direct` object, not `C_raw`."
        ),
        "",
        "6. Does correcting `C_*` change the closure-margin sign or explain the previous failed inequality?",
        (
            f"   Segment-formula `Psi` sign differs from direct on `{segment_sign_change_count}` sampled rows; "
            f"raw-formula sign differs on `{raw_sign_change_count}` sampled rows."
        ),
        "",
        "## Row Notes",
        *row_lines,
    ]
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--max-h", type=int, default=32)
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
