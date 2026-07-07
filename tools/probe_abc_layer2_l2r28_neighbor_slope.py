"""Neighbor-slope diagnostics for the L2-R28 B0/B2 final debts."""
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
    continued_fraction_float,
    convergent_denominators,
    length_classification,
    semiconvergent_denominators,
)
from tools.probe_abc_layer2_l2r28_final_debt import extrema, mod_inverse_top

DEFAULT_INPUTS = (
    Path("working_data/abc_layer2/l2r28_orbit_intersection_intermediate_h0_20260706_rows.csv"),
    Path("working_data/abc_layer2/l2r28_orbit_intersection_block_h_reps_20260706_rows.csv"),
)
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/l2r28_neighbor_slope_orbit_panels_20260706")
TOL = 1e-12


def parse_inputs(values: list[str] | None) -> tuple[Path, ...]:
    if not values:
        return DEFAULT_INPUTS
    return tuple(Path(value) for value in values)


def read_rows(inputs: tuple[Path, ...]) -> list[tuple[Path, dict[str, str]]]:
    rows: list[tuple[Path, dict[str, str]]] = []
    for path in inputs:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                rows.append((path, row))
    return rows


def post_drop_slopes(k: int, m: int, k_inv: int) -> tuple[float, list[int]]:
    values: list[tuple[float, int]] = []
    for length in range(k_inv + 1, m):
        residue = (k * length) % m
        slope = (m - 1 - residue) / (length - k_inv)
        values.append((slope, length))
    if not values:
        return math.inf, []
    min_slope = min(value for value, _ in values)
    lengths = [length for value, length in values if abs(value - min_slope) <= TOL]
    return min_slope, lengths


def farey_relation_fields(k: int, m: int, k_inv: int) -> dict[str, object]:
    q_upper = (k * k_inv + 1) // m
    determinant = m * q_upper - k * k_inv
    upper = Fraction(q_upper, k_inv)
    slope_cf = continued_fraction(Fraction(k, m))
    lambda_cf = continued_fraction_float(LAMBDA_STAR)
    lambda_denoms = convergent_denominators(lambda_cf)
    lambda_semis = semiconvergent_denominators(lambda_cf)
    slope_denoms = convergent_denominators(slope_cf)
    slope_semis = semiconvergent_denominators(slope_cf)
    return {
        "upper_neighbor_Q": q_upper,
        "upper_neighbor": f"{float(upper):.17g}",
        "farey_determinant_mQ_minus_kK": determinant,
        "alpha_lt_lambda_lt_upper_neighbor": int(k / m < LAMBDA_STAR < float(upper)),
        "upper_neighbor_minus_lambda": f"{float(upper) - LAMBDA_STAR:.17g}",
        "slope_cf_terms": compact_ints(slope_cf, limit=32),
        "lambda_cf_terms": compact_ints(lambda_cf, limit=32),
        "K_lambda_cf_class": length_classification([k_inv], lambda_denoms, lambda_semis),
        "K_slope_cf_class": length_classification([k_inv], slope_denoms, slope_semis),
    }


def neighbor_row(row: dict[str, str], *, source: Path) -> dict[str, object]:
    m = int(row["m"])
    k = int(row["ones"])
    h = int(row["h"])
    i_h = int(row["i_h"])
    alpha = k / m
    m_epsilon = m * LAMBDA_STAR - k
    l_star = int(row["critical_L"])
    p_star = int(row["critical_p"])
    r_star = (k * l_star) % m
    delta_star = LAMBDA_STAR * l_star - p_star
    k_inv = mod_inverse_top(k, m)
    min_f, min_lengths, max_f, max_lengths = extrema(k, m)
    post_min, post_lengths = post_drop_slopes(k, m, k_inv)
    if k_inv > l_star:
        active_clearance = (r_star + 1) / (k_inv - l_star)
        active_clearance_text = f"{active_clearance:.17g}"
        active_margin = active_clearance - m_epsilon
        active_pass: int | str = int(m_epsilon < active_clearance + TOL)
    else:
        active_clearance = math.inf
        active_clearance_text = "inf"
        active_margin = math.inf
        active_pass = "automatic"
    neighbor_bound = min(post_min, active_clearance)
    q0 = (m - 1 - k * i_h) % m
    q_i_h = (q0 + k * i_h) % m
    return {
        "source": source.name,
        "n": row["n"],
        "u_delta": row["u_delta"],
        "h": h,
        "m": m,
        "k": k,
        "lambda": f"{LAMBDA_STAR:.17g}",
        "alpha": f"{alpha:.17g}",
        "m_epsilon": f"{m_epsilon:.17g}",
        "L_star": l_star,
        "p_star": p_star,
        "r_star": r_star,
        "delta_star": f"{delta_star:.17g}",
        "K": k_inv,
        "L_min_f": compact_ints(min_lengths, limit=24),
        "L_max_f": compact_ints(max_lengths, limit=24),
        "L_min_f_equals_L_star": int(l_star in min_lengths and abs(delta_star - min_f) <= TOL),
        "L_max_f_equals_K": int(k_inv in max_lengths),
        "post_drop_slope_min": "inf" if math.isinf(post_min) else f"{post_min:.17g}",
        "post_drop_slope_min_L": compact_ints(post_lengths, limit=24),
        "post_drop_pass": int(math.isinf(post_min) or m_epsilon <= post_min + TOL),
        "post_drop_margin": "inf" if math.isinf(post_min) else f"{post_min - m_epsilon:.17g}",
        "active_clearance_slope": active_clearance_text,
        "active_clearance_pass": active_pass,
        "active_clearance_margin": "inf" if math.isinf(active_margin) else f"{active_margin:.17g}",
        "neighbor_slope_bound": "inf" if math.isinf(neighbor_bound) else f"{neighbor_bound:.17g}",
        "neighbor_slope_pass": int(m_epsilon < neighbor_bound + TOL),
        "neighbor_slope_margin": "inf" if math.isinf(neighbor_bound) else f"{neighbor_bound - m_epsilon:.17g}",
        "q0": q0,
        "i_h": i_h,
        "q_i_h": q_i_h,
        "q_i_h_equals_minus_one": int(q_i_h == m - 1),
        "top_congruence_residual": (q0 + k * i_h + 1) % m,
        **farey_relation_fields(k, m, k_inv),
    }


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def summary_markdown(rows: list[dict[str, object]], *, output_prefix: Path) -> str:
    grouped: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        grouped[(int(row["n"]), int(row["u_delta"]))].append(row)
    active_total = sum(1 for row in rows if row["active_clearance_pass"] != "automatic")
    active_pass = sum(int(row["active_clearance_pass"]) for row in rows if row["active_clearance_pass"] != "automatic")
    lines = [
        "# L2-R28 Neighbor-Slope Diagnostic",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        "",
        f"- samples: `{len(rows)}`",
        f"- L_max_f equals K: `{sum(int(row['L_max_f_equals_K']) for row in rows)}/{len(rows)}`",
        f"- post-drop slope passed: `{sum(int(row['post_drop_pass']) for row in rows)}/{len(rows)}`",
        f"- active-clearance slope passed: `{active_pass}/{active_total}` non-automatic",
        f"- neighbor-slope bound passed: `{sum(int(row['neighbor_slope_pass']) for row in rows)}/{len(rows)}`",
        f"- Farey upper-neighbor bound passed: "
        f"`{sum(int(row['alpha_lt_lambda_lt_upper_neighbor']) for row in rows)}/{len(rows)}`",
        f"- q0+k*i_h == -1 mod m: `{sum(int(row['q_i_h_equals_minus_one']) for row in rows)}/{len(rows)}`",
        "",
        "| row | samples | K | post margin | active margin | neighbor margin | CF class |",
        "|---|---:|---:|---:|---:|---:|---|",
    ]
    for key in sorted(grouped):
        group = grouped[key]
        k_values = sorted({str(row["K"]) for row in group})
        post_margins = sorted({str(row["post_drop_margin"]) for row in group})
        active_margins = sorted({str(row["active_clearance_margin"]) for row in group})
        neighbor_margins = sorted({str(row["neighbor_slope_margin"]) for row in group})
        cf_classes = sorted({str(row["K_lambda_cf_class"]) for row in group})
        lines.append(
            f"| `{key}` | {len(group)} | {','.join(k_values)} | {','.join(post_margins[:3])} | "
            f"{','.join(active_margins[:3])} | {','.join(neighbor_margins[:3])} | "
            f"{', '.join(cf_classes[:3])} |"
        )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", action="append", help="Orbit-intersection rows CSV. May repeat.")
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = [neighbor_row(row, source=source) for source, row in read_rows(parse_inputs(args.input))]
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    write_csv(output_csv, rows)
    output_md.write_text(summary_markdown(rows, output_prefix=args.output_prefix))
    for row in rows:
        print(
            f"row=({row['n']},{row['u_delta']}) h={row['h']} K={row['K']} "
            f"post={row['post_drop_pass']} active={row['active_clearance_pass']} "
            f"neighbor={row['neighbor_slope_pass']} qtop={row['q_i_h_equals_minus_one']}",
            flush=True,
        )
    print(f"rows_written={output_csv}", flush=True)
    print(f"summary_written={output_md}", flush=True)


if __name__ == "__main__":
    main()
