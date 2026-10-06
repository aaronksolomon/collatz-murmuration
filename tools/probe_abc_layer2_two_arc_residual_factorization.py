"""Residual factorization audit for the reflected two-arc mass mismatch."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows, parse_fraction_text

DEFAULT_INPUT_CSV = Path("working_data/abc_layer2/reflected_two_arc_kernel_h64_20260704_rows.csv")
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/two_arc_residual_factorization_h64_20260704")


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def safe_div(num: Fraction, den: Fraction) -> Fraction | None:
    if den == 0:
        return None
    return num / den


def candidate_factors(row: dict[str, str]) -> dict[str, Fraction]:
    a_delta = parse_fraction_text(row["A_Delta"])
    a_word = parse_fraction_text(row["A_word"])
    r_2_to_s = parse_fraction_text(row["R_2_to_s"])
    r_s_to_2 = parse_fraction_text(row["R_s_to_2"])
    b_h = parse_fraction_text(row["B_h"])
    c_i = parse_fraction_text(row["C_I"])
    c_ii = parse_fraction_text(row["C_II"])
    one_minus_a = 1 - a_delta
    factors = {
        "1": Fraction(1, 1),
        "A_Delta": a_delta,
        "A_word": a_word,
        "1_minus_A_Delta": one_minus_a,
        "inv_1_minus_A_Delta": 1 / one_minus_a,
        "R_2_to_s": r_2_to_s,
        "R_s_to_2": r_s_to_2,
        "B_h": b_h,
        "C_I": c_i,
        "C_II": c_ii,
    }
    for name, value in tuple(factors.items()):
        if value != 0:
            factors[f"inv_{name}"] = 1 / value
    factors["R_product"] = r_2_to_s * r_s_to_2
    factors["B_over_A"] = b_h / a_delta
    factors["A_over_B"] = a_delta / b_h
    return factors


def build_rows(source_rows: list[dict[str, str]]) -> list[dict[str, object]]:
    by_factor: dict[str, dict[str, object]] = defaultdict(
        lambda: {
            "samples": 0,
            "exact_scaled_hits": 0,
            "constant_quotient_rows": defaultdict(set),
            "sign_match_scaled": 0,
        }
    )
    for row in source_rows:
        key = (int(row["n"]), int(row["u"]))
        aligned = parse_fraction_text(row["aligned_mass"])
        source = parse_fraction_text(row["aligned_mass_source_net"])
        for factor_name, factor in candidate_factors(row).items():
            scaled = aligned * factor
            residual = scaled - source
            item = by_factor[factor_name]
            item["samples"] = int(item["samples"]) + 1
            item["exact_scaled_hits"] = int(item["exact_scaled_hits"]) + int(residual == 0)
            item["sign_match_scaled"] = int(item["sign_match_scaled"]) + int((scaled > 0) == (source > 0))
            quotient = safe_div(source, scaled)
            if quotient is not None:
                item["constant_quotient_rows"][key].add(quotient)

    rows: list[dict[str, object]] = []
    for factor_name, item in by_factor.items():
        quotient_sets = item["constant_quotient_rows"]
        constant_rows = sum(len(values) == 1 for values in quotient_sets.values())
        max_quotient_count = max((len(values) for values in quotient_sets.values()), default=0)
        rows.append(
            {
                "factor": factor_name,
                "samples": item["samples"],
                "exact_scaled_hits": item["exact_scaled_hits"],
                "constant_quotient_rows": constant_rows,
                "max_quotient_count_by_row": max_quotient_count,
                "sign_match_scaled": item["sign_match_scaled"],
            }
        )
    rows.sort(
        key=lambda row: (
            -int(row["exact_scaled_hits"]),
            -int(row["constant_quotient_rows"]),
            int(row["max_quotient_count_by_row"]),
            -int(row["sign_match_scaled"]),
            str(row["factor"]),
        )
    )
    return rows


def summary_markdown(rows: list[dict[str, object]], *, input_csv: Path, output_csv: Path) -> str:
    exact = [row for row in rows if int(row["exact_scaled_hits"]) == int(row["samples"])]
    constant = [row for row in rows if int(row["constant_quotient_rows"]) == 5]
    lines = [
        "# Two-Arc Residual Factorization Audit",
        "",
        f"Input: [{input_csv.name}]({input_csv.name})",
        f"Rows: [{output_csv.name}]({output_csv.name})",
        "",
        f"- candidate factors: `{len(rows)}`",
        f"- exact scaled factors: `{len(exact)}`",
        f"- constant quotient by row: `{len(constant)}`",
        "",
        "## Top Factors",
        "",
    ]
    for row in rows[:20]:
        lines.append(
            "- "
            f"`{row['factor']}`: exact `{row['exact_scaled_hits']}/{row['samples']}`, "
            f"constant quotient rows `{row['constant_quotient_rows']}/5`, "
            f"max quotient count `{row['max_quotient_count_by_row']}`, "
            f"sign match `{row['sign_match_scaled']}/{row['samples']}`"
        )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-csv", type=Path, default=DEFAULT_INPUT_CSV)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = build_rows(read_csv_rows(args.input_csv))
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(output_csv, rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows, input_csv=args.input_csv, output_csv=output_csv))
    print(f"rows_written={output_csv}")
    print(f"summary_written={output_md}")
    print(f"row_count={len(rows)}")


if __name__ == "__main__":
    main()
