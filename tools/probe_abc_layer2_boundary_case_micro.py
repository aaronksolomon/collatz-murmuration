"""Micro audit for a reflected two-arc boundary cancellation case."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows, fraction_text, parse_fraction_text

DEFAULT_SOURCE_CSV = Path(
    "working_data/abc_layer2/word_perturbation_obstruction_cross_parent_1054_h64_20260704_rows.csv"
)
DEFAULT_KERNEL_CSV = Path("working_data/abc_layer2/reflected_two_arc_kernel_cross_parent_1054_h64_20260704_rows.csv")
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/boundary_case_4701_2965_h32_micro_20260704")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def f(text: str) -> Fraction:
    return parse_fraction_text(text)


def approx(value: Fraction) -> str:
    return f"{float(value):.12g}"


def build_rows(
    source_rows: list[dict[str, str]],
    kernel_rows: list[dict[str, str]],
    *,
    n: int,
    u: int,
    center_h: int,
    radius: int,
) -> list[dict[str, object]]:
    kernel_by_h = {
        int(row["h"]): row
        for row in kernel_rows
        if int(row["n"]) == n and int(row["u"]) == u
    }
    source_by_h = {
        int(row["h"]): row
        for row in source_rows
        if int(row["n"]) == n and int(row["u"]) == u
    }
    rows: list[dict[str, object]] = []
    previous: dict[str, Fraction] | None = None
    for h in range(center_h - radius, center_h + radius + 1):
        source = source_by_h[h]
        kernel = kernel_by_h[h]
        psi_0 = f(source["Psi_0"])
        psi_delta = f(source["Psi_delta"])
        green = f(source["green_profile"])
        mu_sigma = f(source["mu_sigma"])
        drift = f(source["transport_drift"])
        c_total = f(source["C_total"])
        green_driver = green + mu_sigma
        closure_margin = c_total - psi_0
        pi_base = int(source["Pi_baseline_formula"])
        pi_defect = int(source["Pi_defect_formula"])
        c_base = int(source["C_baseline_formula"])
        c_defect = int(source["C_defect_formula"])
        current = {
            "psi_delta": psi_delta,
            "green": green,
            "mu_sigma": mu_sigma,
            "drift": drift,
            "green_driver": green_driver,
            "closure_margin": closure_margin,
            "b_h": f(kernel["B_h"]),
            "source_net_margin": f(kernel["closure_margin_source_net"]),
        }
        row = {
            "n": n,
            "u": u,
            "h": h,
            "p": int(source["p"]),
            "b": int(source["b"]),
            "r0": int(source["r0"]),
            "rDelta": int(source["rDelta"]),
            "kappa": int(kernel["kappa"]),
            "sigma_argmax_equals_rDelta": int(source["sigma_argmax_phase"]) == int(source["rDelta"]),
            "Psi_0": fraction_text(psi_0),
            "Psi_Delta": fraction_text(psi_delta),
            "closure_margin_unscaled": fraction_text(closure_margin),
            "green_profile": fraction_text(green),
            "mu_sigma": fraction_text(mu_sigma),
            "green_plus_mu_sigma": fraction_text(green_driver),
            "transport_drift": fraction_text(drift),
            "C_total": fraction_text(c_total),
            "good_sign_regime": int(kernel["good_sign_regime"]),
            "A_Delta": kernel["A_Delta"],
            "B_h": kernel["B_h"],
            "C_I": kernel["C_I"],
            "C_II": kernel["C_II"],
            "source_net_closure_margin": kernel["closure_margin_source_net"],
            "kernel_aligned_flips": int(kernel["kernel_aligned_flips"]),
            "kernel_misaligned_flips": int(kernel["kernel_misaligned_flips"]),
            "kernel_alignment_balance": int(kernel["kernel_alignment_balance"]),
            "segment_flip_count": int(source["segment_flip_count"]),
            "Pi_changed": int(pi_base != pi_defect),
            "Delta_Pi": pi_defect - pi_base,
            "Delta_C": c_defect - c_base,
            "approx_Psi_Delta": approx(psi_delta),
            "approx_green_profile": approx(green),
            "approx_mu_sigma": approx(mu_sigma),
            "approx_transport_drift": approx(drift),
            "approx_closure_margin_unscaled": approx(closure_margin),
            "approx_B_h": approx(current["b_h"]),
            "approx_source_net_margin": approx(current["source_net_margin"]),
        }
        for key, value in current.items():
            if previous is not None:
                row[f"delta_{key}_from_prev_h"] = fraction_text(value - previous[key])
                row[f"approx_delta_{key}_from_prev_h"] = approx(value - previous[key])
            else:
                row[f"delta_{key}_from_prev_h"] = ""
                row[f"approx_delta_{key}_from_prev_h"] = ""
        rows.append(row)
        previous = current
    return rows


def summary_markdown(rows: list[dict[str, object]], *, output_csv: Path) -> str:
    failures = [row for row in rows if parse_fraction_text(str(row["Psi_Delta"])) >= 0]
    min_margin = min(rows, key=lambda row: parse_fraction_text(str(row["source_net_closure_margin"])))
    lines = [
        "# Boundary Case Micro Audit",
        "",
        f"Rows: [{output_csv.name}]({output_csv.name})",
        "",
        "Scope: cross-parent `1054/665` row `(4701,2965)`, local window around the one closure failure.",
        "",
        f"- window: `h={rows[0]['h']}..{rows[-1]['h']}`",
        f"- closure failures in window: `{[(row['h'], row['approx_Psi_Delta']) for row in failures]}`",
        f"- minimum source net margin: `h={min_margin['h']}`, approx `{min_margin['approx_source_net_margin']}`",
        "",
        "## Local Read",
        "",
    ]
    for row in rows:
        lines.append(
            "- "
            f"`h={row['h']}`: `Psi_Delta≈{row['approx_Psi_Delta']}`, "
            f"`G≈{row['approx_green_profile']}`, `mu_sigma≈{row['approx_mu_sigma']}`, "
            f"`T≈{row['approx_transport_drift']}`, `B_h≈{row['approx_B_h']}`, "
            f"`good={row['good_sign_regime']}`, `Pi_changed={row['Pi_changed']}`, "
            f"`align_balance={row['kernel_alignment_balance']}`"
        )
    lines.extend(
        [
            "",
            "Interpretation: the reflected minimizer and good sign cut survive at the failure point; "
            "the miss is a narrow Green/transport cancellation.",
        ]
    )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-csv", type=Path, default=DEFAULT_SOURCE_CSV)
    parser.add_argument("--kernel-csv", type=Path, default=DEFAULT_KERNEL_CSV)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    parser.add_argument("--n", type=int, default=4701)
    parser.add_argument("--u", type=int, default=2965)
    parser.add_argument("--center-h", type=int, default=32)
    parser.add_argument("--radius", type=int, default=2)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = build_rows(
        read_csv(args.source_csv),
        read_csv(args.kernel_csv),
        n=args.n,
        u=args.u,
        center_h=args.center_h,
        radius=args.radius,
    )
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(output_csv, rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows, output_csv=output_csv))
    print(f"rows_written={output_csv}")
    print(f"summary_written={output_md}")
    print(f"row_count={len(rows)}")


if __name__ == "__main__":
    main()
