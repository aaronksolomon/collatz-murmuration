"""B0 width diagnostics for L2-R28 orbit-intersection rows."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer2_l2r28_cut_diagnostic import (
    LAMBDA_STAR,
    compact_ints,
    continued_fraction,
    convergent_denominators,
)
from tools.probe_abc_layer2_l2r28_lemma_a_check import lower_record_pairs
from tools.probe_abc_layer2_l2r28_orbit_intersection import greedy_representation

DEFAULT_INPUTS = (
    Path("working_data/abc_layer2/l2r28_orbit_intersection_intermediate_h0_20260706_rows.csv"),
    Path("working_data/abc_layer2/l2r28_orbit_intersection_block_h_reps_20260706_rows.csv"),
)
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/l2r28_b0_width_orbit_panels_20260706")
TOL = 1e-12


def parse_inputs(values: list[str] | None) -> tuple[Path, ...]:
    if not values:
        return DEFAULT_INPUTS
    return tuple(Path(value) for value in values)


def lower_record_lengths(max_length: int) -> tuple[int, ...]:
    return tuple(pair.length for pair in lower_record_pairs(max(10000, 20 * max_length)) if pair.length <= max_length)


def f_value(length: int, k: int, m: int) -> float:
    return LAMBDA_STAR * length - ((k * length) // m)


def b0_fields(row: dict[str, str], *, source: Path) -> dict[str, object]:
    m = int(row["m"])
    k = int(row["ones"])
    critical_l = int(row["critical_L"])
    critical_p = int(row["critical_p"])
    alpha = k / m
    epsilon = LAMBDA_STAR - alpha

    values = [(f_value(length, k, m), length) for length in range(1, m)]
    min_f = min(value for value, _ in values)
    max_f = max(value for value, _ in values)
    l_min = [length for value, length in values if abs(value - min_f) <= TOL]
    l_max = [length for value, length in values if abs(value - max_f) <= TOL]
    delta_star = LAMBDA_STAR * critical_l - critical_p
    width = max_f - min_f

    if math.gcd(k, m) == 1:
        k_inv = (-pow(k, -1, m)) % m
        if k_inv == 0:
            k_inv = m
        f_k_inv = f_value(k_inv, k, m) if 1 <= k_inv < m else ""
        k_inv_in_l_max = int(k_inv in l_max)
        sharp_pass = "" if f_k_inv == "" else int(epsilon * k_inv < delta_star + 1 / m + TOL)
        upper_q = (k * k_inv + 1) // m if 1 <= k_inv < m else ""
        upper_neighbor = "" if upper_q == "" else upper_q / k_inv
        farey_pass = "" if upper_neighbor == "" else int(alpha < LAMBDA_STAR < upper_neighbor)
        upper_margin = "" if upper_neighbor == "" else upper_neighbor - LAMBDA_STAR
        epsilon_m_k = "" if upper_neighbor == "" else epsilon * m * k_inv
        epsilon_m_k_margin = "" if epsilon_m_k == "" else 1 - epsilon_m_k
    else:
        k_inv = ""
        f_k_inv = ""
        k_inv_in_l_max = ""
        sharp_pass = ""
        upper_q = ""
        upper_neighbor = ""
        farey_pass = ""
        upper_margin = ""
        epsilon_m_k = ""
        epsilon_m_k_margin = ""

    alpha_cf = continued_fraction(Fraction(k, m))
    alpha_denoms = tuple(den for den in convergent_denominators(alpha_cf) if den <= m)
    lambda_records = lower_record_lengths(m - 1)
    l_max_alpha_reps = ";".join(greedy_representation(length, alpha_denoms) for length in l_max[:8])
    l_max_lambda_reps = ";".join(greedy_representation(length, lambda_records) for length in l_max[:8])

    return {
        "source": source.name,
        "n": row["n"],
        "u_delta": row["u_delta"],
        "h": row["h"],
        "m": m,
        "k": k,
        "alpha": f"{alpha:.17g}",
        "epsilon": f"{epsilon:.17g}",
        "critical_pair": row["critical_pair"],
        "critical_L": critical_l,
        "critical_p": critical_p,
        "delta_star_from_critical": f"{delta_star:.17g}",
        "delta_star_min_f": f"{min_f:.17g}",
        "L_min": compact_ints(l_min, limit=24),
        "L_min_matches_critical": int(critical_l in l_min and abs(delta_star - min_f) <= TOL),
        "max_f": f"{max_f:.17g}",
        "L_max": compact_ints(l_max, limit=24),
        "width_f": f"{width:.17g}",
        "B0_width_pass": int(width < 1 - TOL),
        "B0_width_margin": f"{1 - width:.17g}",
        "D_count": row.get("D_count", ""),
        "D_count_equals_m_minus_1": int(row.get("D_count", "") == str(m - 1)),
        "K_prefix": row.get("D_prefix_generates_full_intersection_count", ""),
        "K_inv": k_inv,
        "upper_neighbor_Q": upper_q,
        "upper_neighbor": "" if upper_neighbor == "" else f"{upper_neighbor:.17g}",
        "alpha_lt_lambda_lt_upper_neighbor": farey_pass,
        "upper_neighbor_minus_lambda": "" if upper_margin == "" else f"{upper_margin:.17g}",
        "epsilon_m_K": "" if epsilon_m_k == "" else f"{epsilon_m_k:.17g}",
        "epsilon_m_K_lt_1": "" if epsilon_m_k == "" else int(epsilon_m_k < 1 + TOL),
        "epsilon_m_K_margin": "" if epsilon_m_k_margin == "" else f"{epsilon_m_k_margin:.17g}",
        "f_K_inv": "" if f_k_inv == "" else f"{f_k_inv:.17g}",
        "K_inv_in_L_max": k_inv_in_l_max,
        "sharp_condition_pass": sharp_pass,
        "sharp_condition_margin": ""
        if f_k_inv == ""
        else f"{delta_star + 1 / m - epsilon * int(k_inv):.17g}",
        "K_prefix_equals_K_inv": ""
        if k_inv == "" or row.get("D_prefix_generates_full_intersection_count", "") == ""
        else int(int(row["D_prefix_generates_full_intersection_count"]) == k_inv),
        "L_max_alpha_ostrowski_greedy": l_max_alpha_reps,
        "L_max_lambda_lower_record_greedy": l_max_lambda_reps,
    }


def read_rows(inputs: tuple[Path, ...]) -> list[tuple[Path, dict[str, str]]]:
    rows: list[tuple[Path, dict[str, str]]] = []
    for path in inputs:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                rows.append((path, row))
    return rows


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def summary_markdown(rows: list[dict[str, object]], *, output_prefix: Path) -> str:
    grouped: dict[tuple[str, str], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        grouped[(str(row["n"]), str(row["u_delta"]))].append(row)
    farey_count = sum(
        int(row["alpha_lt_lambda_lt_upper_neighbor"])
        for row in rows
        if row["alpha_lt_lambda_lt_upper_neighbor"] != ""
    )
    farey_total = sum(1 for row in rows if row["alpha_lt_lambda_lt_upper_neighbor"] != "")
    epsilon_m_k_count = sum(int(row["epsilon_m_K_lt_1"]) for row in rows if row["epsilon_m_K_lt_1"] != "")
    epsilon_m_k_total = sum(1 for row in rows if row["epsilon_m_K_lt_1"] != "")
    lines = [
        "# L2-R28 B0 Width Diagnostic",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        "",
        f"- samples: `{len(rows)}`",
        f"- B0 width passed: `{sum(int(row['B0_width_pass']) for row in rows)}/{len(rows)}`",
        "- critical pair is min f: "
        f"`{sum(int(row['L_min_matches_critical']) for row in rows)}/{len(rows)}`",
        "- D count equals m-1: "
        f"`{sum(int(row['D_count_equals_m_minus_1']) for row in rows)}/{len(rows)}`",
        "- K_inv is a max-f length: "
        f"`{sum(int(row['K_inv_in_L_max']) for row in rows if row['K_inv_in_L_max'] != '')}/"
        f"{sum(1 for row in rows if row['K_inv_in_L_max'] != '')}`",
        "- sharp condition passed: "
        f"`{sum(int(row['sharp_condition_pass']) for row in rows if row['sharp_condition_pass'] != '')}/"
        f"{sum(1 for row in rows if row['sharp_condition_pass'] != '')}`",
        f"- Farey upper-neighbor bound passed: `{farey_count}/{farey_total}`",
        f"- epsilon*m*K < 1 passed: `{epsilon_m_k_count}/{epsilon_m_k_total}`",
        "",
        "| row | samples | critical | width margin | Farey margin | K_prefix | K_inv | K=max | Farey | L_max |",
        "|---|---:|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for key in sorted(grouped, key=lambda item: (int(item[0]), int(item[1]))):
        group = grouped[key]
        margins = sorted({str(row["B0_width_margin"]) for row in group})
        prefixes = sorted({str(row["K_prefix"]) for row in group})
        k_inv = sorted({str(row["K_inv"]) for row in group})
        kmax = sum(int(row["K_inv_in_L_max"]) for row in group if row["K_inv_in_L_max"] != "")
        farey = sum(
            int(row["alpha_lt_lambda_lt_upper_neighbor"])
            for row in group
            if row["alpha_lt_lambda_lt_upper_neighbor"] != ""
        )
        l_max = sorted({str(row["L_max"]) for row in group})
        critical = sorted({str(row["critical_pair"]) for row in group})
        farey_margins = sorted({str(row["upper_neighbor_minus_lambda"]) for row in group})
        lines.append(
            f"| `({key[0]},{key[1]})` | {len(group)} | {','.join(critical)} | "
            f"{','.join(margins[:3])} | {','.join(farey_margins[:3])} | "
            f"{','.join(prefixes)} | {','.join(k_inv)} | "
            f"{kmax}/{len(group)} | {farey}/{len(group)} | {', '.join(l_max[:3])} |"
        )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", action="append", help="Orbit-intersection rows CSV. May repeat.")
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    inputs = parse_inputs(args.input)
    output_rows: list[dict[str, object]] = []
    for source, row in read_rows(inputs):
        output_row = b0_fields(row, source=source)
        output_rows.append(output_row)
        print(
            f"row=({output_row['n']},{output_row['u_delta']}) h={output_row['h']} "
            f"width={output_row['width_f']} pass={output_row['B0_width_pass']} "
            f"K={output_row['K_inv']} Kmax={output_row['K_inv_in_L_max']}",
            flush=True,
        )
    rows_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    write_csv(rows_csv, output_rows)
    summary_md.write_text(summary_markdown(output_rows, output_prefix=args.output_prefix))
    print(f"rows_written={rows_csv}", flush=True)
    print(f"summary_written={summary_md}", flush=True)


if __name__ == "__main__":
    main()
