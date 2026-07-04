"""Compact Section 24 classifier for Green cost, tropical driver, and transport drift."""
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

from tools.probe_abc_layer2_corrected_green_witness import (
    append_csv_rows,
    fraction_text,
    parse_fraction_text,
    sign_text,
)

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/transport_spike_classifier_small_panel"
DEFAULT_INPUTS = (
    "working_data/abc_layer2/word_perturbation_obstruction_small_1997_rows.csv",
    "working_data/abc_layer2/word_perturbation_obstruction_small_3929_rows.csv",
    "working_data/abc_layer2/word_perturbation_obstruction_small_7205_rows.csv",
)


def parse_input_paths(values: list[str]) -> tuple[Path, ...]:
    paths: list[Path] = []
    for value in values:
        for chunk in value.split(","):
            item = chunk.strip()
            if item:
                paths.append(Path(item))
    return tuple(paths)


def safe_ratio(numerator: Fraction, denominator: Fraction) -> Fraction:
    if denominator == 0:
        return Fraction(0, 1)
    return numerator / denominator


def read_word_rows(paths: tuple[Path, ...]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for path in paths:
        if not path.exists():
            raise FileNotFoundError(path)
        with path.open(newline="") as handle:
            rows.extend(csv.DictReader(handle))
    return rows


def classify_rows(
    rows: list[dict[str, str]],
    *,
    spike_ratio: Fraction,
    progress_every: int = 0,
) -> list[dict[str, object]]:
    classified: list[dict[str, object]] = []
    for index, row in enumerate(rows, start=1):
        n = int(row["n"])
        green = parse_fraction_text(row["green_profile"])
        mu_sigma = parse_fraction_text(row["mu_sigma"])
        drift = parse_fraction_text(row["transport_drift"])
        c_total = parse_fraction_text(row["C_total"])
        psi_0 = parse_fraction_text(row["Psi_0"])
        psi_delta = parse_fraction_text(row["Psi_delta"])
        closure_margin = c_total - psi_0

        pi_changed = int(row["Pi_baseline_formula"]) != int(row["Pi_defect_formula"])
        c_changed = int(row["C_baseline_formula"]) != int(row["C_defect_formula"])
        segment_word_changed = int(row.get("segment_word_changed", int(pi_changed or c_changed)))
        segment_flip_count = int(row.get("segment_flip_count", 0))

        green_abs = abs(green)
        drift_abs = abs(drift)
        transport_spike_by_green = green_abs != 0 and drift_abs >= spike_ratio * green_abs
        transport_spike_by_driver = drift_abs >= abs(mu_sigma)
        transport_spike_flag = int(transport_spike_by_green or transport_spike_by_driver)
        if transport_spike_by_green and transport_spike_by_driver:
            spike_reason = "green_ratio;driver"
        elif transport_spike_by_green:
            spike_reason = "green_ratio"
        elif transport_spike_by_driver:
            spike_reason = "driver"
        else:
            spike_reason = ""

        r0 = int(row["r0"])
        r_delta = int(row["rDelta"])
        sigma_argmax = int(row["sigma_argmax_phase"])
        p = int(row["p"])

        classified.append(
            {
                "n": n,
                "u": int(row["u"]),
                "baseline_u": int(row["baseline_u"]),
                "parent_P": int(row["parent_P"]),
                "parent_Q": int(row["parent_Q"]),
                "Delta": int(row["Delta"]),
                "h": int(row["h"]),
                "p": p,
                "r0": r0,
                "rDelta": r_delta,
                "sigma_argmax_phase": sigma_argmax,
                "G_prof": fraction_text(green),
                "mu_sigma": fraction_text(mu_sigma),
                "T_drift": fraction_text(drift),
                "C_total": fraction_text(c_total),
                "Psi_0": fraction_text(psi_0),
                "Psi_Delta": fraction_text(psi_delta),
                "closure_margin": fraction_text(closure_margin),
                "green_cost_ratio_abs_G_over_abs_Psi0": fraction_text(safe_ratio(green_abs, abs(psi_0))),
                "driver_ratio_mu_sigma_over_abs_G": fraction_text(safe_ratio(mu_sigma, green_abs)),
                "drift_ratio_abs_T_over_abs_G": fraction_text(safe_ratio(drift_abs, green_abs)),
                "transport_spike_flag": transport_spike_flag,
                "transport_spike_reason": spike_reason,
                "segment_word_changed": segment_word_changed,
                "segment_flip_count": segment_flip_count,
                "segment_flip_positions": row.get("segment_flip_positions", ""),
                "segment_flip_signature": row.get("segment_flip_signature", ""),
                "Pi_changed": int(pi_changed),
                "C_changed": int(c_changed),
                "Delta_Pi": int(row["Pi_defect_formula"]) - int(row["Pi_baseline_formula"]),
                "Delta_C": int(row["C_defect_formula"]) - int(row["C_baseline_formula"]),
                "r_delta_minus_r0": (r_delta - r0) % n,
                "sigma_argmax_minus_r0": (sigma_argmax - r0) % n,
                "sigma_argmax_minus_p": (sigma_argmax - p) % n,
                "sigma_argmax_equals_rDelta": int(sigma_argmax == r_delta),
                "mu_sigma_dominates_green_cost": int(mu_sigma > green_abs),
                "sign_G_prof": sign_text(green),
                "sign_T_drift": sign_text(drift),
                "criterion_pass": int(row["criterion_pass"]),
                "direct_negative": int(row["direct_negative"]),
                "criterion_match_flag": int(row["criterion_match_flag"]),
            }
        )
        if progress_every > 0 and index % progress_every == 0:
            print(f"progress classified={index}/{len(rows)} row={row['n']}:{row['u']} h={row['h']}", flush=True)
    classified.sort(key=lambda item: (int(item["n"]), int(item["u"]), int(item["h"])))
    return classified


def summary_markdown(rows: list[dict[str, object]], *, spike_ratio: Fraction) -> str:
    by_row: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        by_row[(int(row["n"]), int(row["u"]))].append(row)

    lines = [
        "# Transport Spike Classifier",
        "",
        "Outputs: [rows](transport_spike_classifier_small_panel_rows.csv), "
        "[summary](transport_spike_classifier_small_panel_summary.md)",
        "",
        f"Spike threshold: `abs(T_drift) >= {fraction_text(spike_ratio)} * abs(G_prof)` or "
        "`abs(T_drift) >= abs(mu_sigma)`.",
        "",
        "## Panel Read",
        "",
        f"- samples: `{len(rows)}`",
        f"- `G_prof < 0`: `{sum(str(row['sign_G_prof']) == '-' for row in rows)}/{len(rows)}`",
        f"- `mu_sigma > abs(G_prof)`: `{sum(int(row['mu_sigma_dominates_green_cost']) for row in rows)}/{len(rows)}`",
        f"- transport spikes: `{sum(int(row['transport_spike_flag']) for row in rows)}/{len(rows)}`",
        f"- segment word changed: `{sum(int(row['segment_word_changed']) for row in rows)}/{len(rows)}`",
        f"- `Pi` changed: `{sum(int(row['Pi_changed']) for row in rows)}/{len(rows)}`",
        f"- `C` changed: `{sum(int(row['C_changed']) for row in rows)}/{len(rows)}`",
        f"- `sigma_argmax == rDelta`: `{sum(int(row['sigma_argmax_equals_rDelta']) for row in rows)}/{len(rows)}`",
        "",
        "## Row Summary",
    ]

    for (n, u), items in sorted(by_row.items()):
        items.sort(key=lambda item: int(item["h"]))
        green_ratios = [parse_fraction_text(str(item["green_cost_ratio_abs_G_over_abs_Psi0"])) for item in items]
        driver_ratios = [parse_fraction_text(str(item["driver_ratio_mu_sigma_over_abs_G"])) for item in items]
        drift_ratios = [parse_fraction_text(str(item["drift_ratio_abs_T_over_abs_G"])) for item in items]
        sigma_offsets = sorted({int(item["sigma_argmax_minus_r0"]) for item in items})
        spike_h = [int(item["h"]) for item in items if int(item["transport_spike_flag"])]
        segment_flip_counts = sorted({int(item["segment_flip_count"]) for item in items})
        lines.append(
            "- "
            f"`({n},{u})`: spikes `{spike_h}`, "
            f"`sigma_argmax-r0` `{sigma_offsets}`, "
            f"segment flip counts `{segment_flip_counts}`, "
            f"`|G|/|Psi0| approx` `[{float(min(green_ratios)):.6g}, {float(max(green_ratios)):.6g}]`, "
            f"`mu_sigma/|G| approx` `[{float(min(driver_ratios)):.6g}, {float(max(driver_ratios)):.6g}]`, "
            f"`|T|/|G| approx` `[{float(min(drift_ratios)):.6g}, {float(max(drift_ratios)):.6g}]`"
        )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-csv", action="append", default=[])
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    parser.add_argument("--spike-ratio", default="1/4")
    parser.add_argument("--progress-every", type=int, default=0)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_paths = parse_input_paths(args.input_csv) if args.input_csv else tuple(Path(path) for path in DEFAULT_INPUTS)
    rows = classify_rows(
        read_word_rows(input_paths),
        spike_ratio=parse_fraction_text(args.spike_ratio),
        progress_every=args.progress_every,
    )
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(output_csv, rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows, spike_ratio=parse_fraction_text(args.spike_ratio)))
    print(f"rows_written={output_csv}")
    print(f"summary_written={output_md}")
    print(f"row_count={len(rows)}")


if __name__ == "__main__":
    main()
