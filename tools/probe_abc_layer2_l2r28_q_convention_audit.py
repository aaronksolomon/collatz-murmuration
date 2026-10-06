"""Audit the mechanical q-coordinate convention for L2-R28 orbit outputs."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer2_l2r28_cut_diagnostic import compact_ints

DEFAULT_ROW_INPUTS = (
    Path("working_data/abc_layer2/l2r28_orbit_intersection_intermediate_h0_20260706_rows.csv"),
    Path("working_data/abc_layer2/l2r28_orbit_intersection_block_h_reps_20260706_rows.csv"),
)
DEFAULT_CUT_INPUTS = (
    Path("working_data/abc_layer2/l2r28_orbit_intersection_intermediate_h0_20260706_cuts.csv"),
    Path("working_data/abc_layer2/l2r28_orbit_intersection_block_h_reps_20260706_cuts.csv"),
)
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/l2r28_q_convention_audit_orbit_panels_20260706")


def parse_paths(values: list[str] | None, defaults: tuple[Path, ...]) -> tuple[Path, ...]:
    if not values:
        return defaults
    return tuple(Path(value) for value in values)


def read_rows(paths: tuple[Path, ...]) -> dict[tuple[str, str, str], dict[str, str]]:
    rows: dict[tuple[str, str, str], dict[str, str]] = {}
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                rows[(row["n"], row["u_delta"], row["h"])] = row
    return rows


def read_cut_groups(paths: tuple[Path, ...]) -> dict[tuple[str, str, str], list[dict[str, str]]]:
    groups: dict[tuple[str, str, str], list[dict[str, str]]] = defaultdict(list)
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                groups[(row["n"], row["u_delta"], row["h"])].append(row)
    return groups


def q_from_beta(beta_text: str, m: int) -> int:
    return int(float(beta_text) * m + 1e-7) % m


def audit_sample(row: dict[str, str], cuts: list[dict[str, str]]) -> dict[str, object]:
    m = int(row["m"])
    k = int(row["ones"])
    i_h = int(row["i_h"])
    ordered = sorted(cuts, key=lambda item: int(item["cut"]))
    q_by_cut = {int(item["cut"]): q_from_beta(item["beta"], m) for item in ordered}
    q0 = q_by_cut[0]
    step_failures = [
        cut
        for cut in range(m)
        if q_by_cut[(cut + 1) % m] != (q_by_cut[cut] + k) % m
    ]
    q_i_h_from_cut_table = q_by_cut[i_h]
    q_i_h_from_affine = (q0 + k * i_h) % m
    top_cuts = sorted({cut for cut, q_value in q_by_cut.items() if q_value == m - 1})
    avoiding_cuts = sorted({int(item["cut"]) for item in ordered if int(item["avoids_all_D"]) == 1})
    return {
        "n": row["n"],
        "u_delta": row["u_delta"],
        "h": row["h"],
        "m": m,
        "k": k,
        "i_h": i_h,
        "q0_from_cut0": q0,
        "q_i_h_from_cut_table": q_i_h_from_cut_table,
        "q_i_h_from_q0_plus_k_i_h": q_i_h_from_affine,
        "q_i_h_equals_m_minus_1": int(q_i_h_from_cut_table == m - 1),
        "q0_plus_k_i_h_congruence_pass": int(q_i_h_from_affine == m - 1),
        "top_cuts": compact_ints(top_cuts, limit=24),
        "top_cut_count": len(top_cuts),
        "top_cut_equals_i_h": int(top_cuts == [i_h]),
        "avoiding_cuts": compact_ints(avoiding_cuts, limit=24),
        "avoiding_cut_equals_top_cut": int(avoiding_cuts == top_cuts),
        "q_step_plus_k_fail_count": len(step_failures),
        "q_step_plus_k_failures": compact_ints(step_failures, limit=24),
    }


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def summary_markdown(rows: list[dict[str, object]], *, output_prefix: Path) -> str:
    lines = [
        "# L2-R28 q-Convention Audit",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        "",
        f"- samples: `{len(rows)}`",
        f"- q(i+1)=q(i)+k passed: `{sum(int(row['q_step_plus_k_fail_count']) == 0 for row in rows)}/{len(rows)}`",
        "- q0+k*i_h == -1 mod m from cut-zero q0: "
        f"`{sum(int(row['q0_plus_k_i_h_congruence_pass']) for row in rows)}/{len(rows)}`",
        f"- q(i_h)=m-1 from cut table: `{sum(int(row['q_i_h_equals_m_minus_1']) for row in rows)}/{len(rows)}`",
        f"- top cut equals i_h: `{sum(int(row['top_cut_equals_i_h']) for row in rows)}/{len(rows)}`",
        f"- avoiding cut equals top cut: `{sum(int(row['avoiding_cut_equals_top_cut']) for row in rows)}/{len(rows)}`",
        "",
    ]
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", action="append", help="Orbit-intersection rows CSV. May repeat.")
    parser.add_argument("--cuts", action="append", help="Orbit-intersection cuts CSV. May repeat.")
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows_by_key = read_rows(parse_paths(args.rows, DEFAULT_ROW_INPUTS))
    cuts_by_key = read_cut_groups(parse_paths(args.cuts, DEFAULT_CUT_INPUTS))
    output_rows: list[dict[str, object]] = []
    for key, row in sorted(rows_by_key.items(), key=lambda item: (int(item[0][0]), int(item[0][1]), int(item[0][2]))):
        output_rows.append(audit_sample(row, cuts_by_key[key]))
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    write_csv(output_csv, output_rows)
    output_md.write_text(summary_markdown(output_rows, output_prefix=args.output_prefix))
    print(f"rows_written={output_csv}", flush=True)
    print(f"summary_written={output_md}", flush=True)


if __name__ == "__main__":
    main()
