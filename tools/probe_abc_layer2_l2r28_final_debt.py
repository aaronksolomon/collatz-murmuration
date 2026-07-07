"""Final-debt diagnostics for the L2-R28 Layer-2 close."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import math
from collections import defaultdict
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer2_l2r28_b0_width import f_value
from tools.probe_abc_layer2_l2r28_cut_diagnostic import LAMBDA_STAR, compact_ints

DEFAULT_INPUTS = (
    Path("working_data/abc_layer2/l2r28_orbit_intersection_intermediate_h0_20260706_rows.csv"),
    Path("working_data/abc_layer2/l2r28_orbit_intersection_block_h_reps_20260706_rows.csv"),
)
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/l2r28_final_debt_orbit_panels_20260706")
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


def mod_inverse_top(k: int, m: int) -> int:
    value = (-pow(k, -1, m)) % m
    return m if value == 0 else value


def residue_drop_slope(k: int, m: int, k_inv: int) -> tuple[float, list[int]]:
    slopes: list[tuple[float, int]] = []
    for length in range(k_inv + 1, m):
        residue = (k * length) % m
        slope = (m - 1 - residue) / (m * (length - k_inv))
        slopes.append((slope, length))
    if not slopes:
        return math.inf, []
    min_slope = min(slope for slope, _ in slopes)
    lengths = [length for slope, length in slopes if abs(slope - min_slope) <= TOL]
    return min_slope, lengths


def extrema(k: int, m: int) -> tuple[float, list[int], float, list[int]]:
    values = [(f_value(length, k, m), length) for length in range(1, m)]
    min_f = min(value for value, _ in values)
    max_f = max(value for value, _ in values)
    min_lengths = [length for value, length in values if abs(value - min_f) <= TOL]
    max_lengths = [length for value, length in values if abs(value - max_f) <= TOL]
    return min_f, min_lengths, max_f, max_lengths


def final_debt_row(row: dict[str, str], *, source: Path) -> dict[str, object]:
    m = int(row["m"])
    k = int(row["ones"])
    h = int(row["h"])
    i_h = int(row["i_h"])
    parent_p = int(row["parent_P"])
    p = int(row["p"])
    chi_rab = int(row["Chi_rab"])
    q_h = int(row["q_h"])
    n = int(row["n"])
    alpha = k / m
    epsilon = LAMBDA_STAR - alpha
    l_star = int(row["critical_L"])
    p_star = int(row["critical_p"])
    delta_star = LAMBDA_STAR * l_star - p_star
    min_f, min_lengths, max_f, max_lengths = extrema(k, m)
    k_inv = mod_inverse_top(k, m)
    post_k_slope, post_k_lengths = residue_drop_slope(k, m, k_inv)
    r_star = (k * l_star) % m
    b03_left = epsilon * (k_inv - l_star)
    b03_right = (r_star + 1) / m

    beta_i_h = float(row["beta_i_h"])
    q_i_h_from_beta = math.floor(beta_i_h * m + 1e-7)
    q0 = (m - 1 - k * i_h) % m
    q_i_h_from_congruence = (q0 + k * i_h) % m
    top_cut = (pow(k, -1, m) * (m - 1 - q0)) % m
    congruence_residual = (q0 + k * i_h + 1) % m

    return {
        "source": source.name,
        "n": n,
        "u_delta": row["u_delta"],
        "parent_P": row["parent_P"],
        "parent_Q": row["parent_Q"],
        "h": h,
        "p": p,
        "Chi_rab": chi_rab,
        "q_h": q_h,
        "m": m,
        "k": k,
        "alpha": f"{alpha:.17g}",
        "epsilon": f"{epsilon:.17g}",
        "L_star": l_star,
        "p_star": p_star,
        "delta_star": f"{delta_star:.17g}",
        "K_inv": k_inv,
        "L_min_f": compact_ints(min_lengths, limit=24),
        "L_max_f": compact_ints(max_lengths, limit=24),
        "L_min_f_equals_L_star": int(l_star in min_lengths and abs(delta_star - min_f) <= TOL),
        "L_max_f_equals_K_inv": int(k_inv in max_lengths),
        "post_K_min_drop_slope": "inf" if math.isinf(post_k_slope) else f"{post_k_slope:.17g}",
        "post_K_min_drop_lengths": compact_ints(post_k_lengths, limit=24),
        "epsilon_le_post_K_min_drop_slope": int(math.isinf(post_k_slope) or epsilon <= post_k_slope + TOL),
        "post_K_drop_margin": "inf" if math.isinf(post_k_slope) else f"{post_k_slope - epsilon:.17g}",
        "r_star": r_star,
        "B03_left": f"{b03_left:.17g}",
        "B03_right": f"{b03_right:.17g}",
        "B03_pass": int(b03_left < b03_right + TOL),
        "B03_margin": f"{b03_right - b03_left:.17g}",
        "i_h": i_h,
        "beta_i_h": row["beta_i_h"],
        "q0": q0,
        "q_i_h_from_beta_floor": q_i_h_from_beta,
        "q_i_h_from_congruence": q_i_h_from_congruence,
        "q_top": m - 1,
        "q_i_h_equals_m_minus_1": int(q_i_h_from_congruence == m - 1 and q_i_h_from_beta == m - 1),
        "top_cut_from_q0": top_cut,
        "top_cut_equals_i_h": int(top_cut == i_h),
        "parent_anchor_formula": "q_h=(parent_P+2+Chi_rab-h) mod n; i_h=phase_to_index[q_h]",
        "parent_anchor_formula_values": f"q_h=({parent_p}+2+{chi_rab}-{h}) mod {n}={q_h}; i_h={i_h}",
        "top_congruence": "q0+k*i_h == -1 mod m",
        "top_congruence_values": f"{q0}+{k}*{i_h} == -1 mod {m}",
        "top_congruence_residual": congruence_residual,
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
    lines = [
        "# L2-R28 Final Debt Diagnostic",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        "",
        f"- samples: `{len(rows)}`",
        f"- L_min_f equals L_star: `{sum(int(row['L_min_f_equals_L_star']) for row in rows)}/{len(rows)}`",
        f"- L_max_f equals K_inv: `{sum(int(row['L_max_f_equals_K_inv']) for row in rows)}/{len(rows)}`",
        "- epsilon <= post-K drop slope: "
        f"`{sum(int(row['epsilon_le_post_K_min_drop_slope']) for row in rows)}/{len(rows)}`",
        f"- B03 passed: `{sum(int(row['B03_pass']) for row in rows)}/{len(rows)}`",
        f"- q(i_h)=m-1: `{sum(int(row['q_i_h_equals_m_minus_1']) for row in rows)}/{len(rows)}`",
        f"- top cut equals i_h: `{sum(int(row['top_cut_equals_i_h']) for row in rows)}/{len(rows)}`",
        "",
        "| row | samples | L* | K | drop margin | B03 margin | top cuts |",
        "|---|---:|---:|---:|---:|---:|---|",
    ]
    for key in sorted(grouped):
        group = grouped[key]
        l_star = sorted({str(row["L_star"]) for row in group})
        k_inv = sorted({str(row["K_inv"]) for row in group})
        drop_margins = sorted({str(row["post_K_drop_margin"]) for row in group})
        b03_margins = sorted({str(row["B03_margin"]) for row in group})
        top_cuts = sorted({str(row["top_cut_from_q0"]) for row in group}, key=lambda value: int(value))
        lines.append(
            f"| `{key}` | {len(group)} | {','.join(l_star)} | {','.join(k_inv)} | "
            f"{','.join(drop_margins[:3])} | {','.join(b03_margins[:3])} | "
            f"{compact_ints([int(value) for value in top_cuts], limit=16)} |"
        )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", action="append", help="Orbit-intersection rows CSV. May repeat.")
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = [final_debt_row(row, source=source) for source, row in read_rows(parse_inputs(args.input))]
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    write_csv(output_csv, rows)
    output_md.write_text(summary_markdown(rows, output_prefix=args.output_prefix))
    for row in rows:
        print(
            f"row=({row['n']},{row['u_delta']}) h={row['h']} "
            f"K={row['K_inv']} max={row['L_max_f_equals_K_inv']} "
            f"B03={row['B03_pass']} qtop={row['q_i_h_equals_m_minus_1']}",
            flush=True,
        )
    print(f"rows_written={output_csv}", flush=True)
    print(f"summary_written={output_md}", flush=True)


if __name__ == "__main__":
    main()
