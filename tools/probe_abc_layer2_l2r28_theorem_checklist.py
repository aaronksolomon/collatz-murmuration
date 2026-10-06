"""Theorem-facing L2-R28 finite critical-window checklist."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Any

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_abc_layer2_forward_interval_gap import choose_common_chi
from tools.probe_abc_layer2_l2r28_cut_diagnostic import (
    LAMBDA_STAR,
    TOL,
    compact_ints,
    continued_fraction,
    continued_fraction_float,
    convergent_denominators,
    endpoint_suffix_min_lengths,
    length_classification,
    semiconvergent_denominators,
    suffix_ones,
    suffix_word,
)
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values
from tools.probe_abc_layer2_reflected_ab_boundary import fast_cycle_coordinate_vector
from tools.probe_abc_layer2_run_cocycle_dominance import transition_skeleton
from tools.probe_abc_layer2_two_arc_green_frontier import parse_cases_spec

DEFAULT_CASES = (
    "1997:1259:84:53,"
    "3929:2477:84:53,"
    "7205:4545:84:53,"
    "14177:8943:1054:665,"
    "22619:14270:1054:665,"
    "23673:14935:1054:665,"
    "24727:15600:1054:665"
)
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/l2r28_theorem_checklist_20260706")


class StreamingCsvWriter:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.handle: Any = None
        self.writer: csv.DictWriter[str] | None = None

    def __enter__(self) -> "StreamingCsvWriter":
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.handle = self.path.open("w", newline="")
        return self

    def write_row(self, row: dict[str, object]) -> None:
        if self.writer is None:
            self.writer = csv.DictWriter(self.handle, fieldnames=list(row))
            self.writer.writeheader()
        self.writer.writerow(row)
        self.handle.flush()

    def __exit__(self, *args: object) -> None:
        if self.handle is not None:
            self.handle.close()


def all_window_counts(c_values: tuple[int, ...], length: int) -> list[int]:
    return [suffix_ones(c_values, endpoint, length) for endpoint in range(len(c_values))]


def reflected_barrier_stats(
    c_values: tuple[int, ...],
    endpoint: int,
    critical_l: int,
    critical_p: int,
) -> dict[str, object]:
    margins: list[tuple[float, int, int, float]] = []
    for length in range(1, len(c_values)):
        count = suffix_ones(c_values, endpoint, length)
        barrier = critical_p + LAMBDA_STAR * (length - critical_l)
        margins.append((barrier - count, length, count, barrier))
    min_margin = min(value for value, _, _, _ in margins)
    equality_lengths = [length for value, length, _, _ in margins if abs(value) <= TOL]
    nearest = [item for item in margins if abs(item[0] - min_margin) <= TOL]
    nearest_lengths = [length for _, length, _, _ in nearest]
    nearest_pairs = [f"{length}:{count}" for _, length, count, _ in nearest]
    return {
        "barrier_pass": int(min_margin >= -TOL),
        "barrier_min_margin": f"{min_margin:.17g}",
        "barrier_equality_lengths": compact_ints(equality_lengths, limit=24),
        "barrier_nearest_lengths": compact_ints(nearest_lengths, limit=24),
        "barrier_nearest_pairs": ";".join(nearest_pairs[:24])
        + (f";...;count={len(nearest_pairs)}" if len(nearest_pairs) > 24 else ""),
    }


def classify_pair(length: int, slope_num: int, slope_den: int) -> dict[str, object]:
    slope_cf = continued_fraction(Fraction(slope_num, slope_den))
    slope_denoms = convergent_denominators(slope_cf)
    slope_semis = semiconvergent_denominators(slope_cf)
    lambda_cf = continued_fraction_float(LAMBDA_STAR)
    lambda_denoms = convergent_denominators(lambda_cf)
    lambda_semis = semiconvergent_denominators(lambda_cf)
    return {
        "slope_cf_terms": compact_ints(slope_cf, limit=20),
        "slope_cf_denominators": compact_ints(slope_denoms, limit=20),
        "lambda_cf_terms": compact_ints(lambda_cf, limit=20),
        "lambda_cf_denominators": compact_ints(lambda_denoms, limit=20),
        "critical_L_slope_cf_class": length_classification([length], slope_denoms, slope_semis),
        "critical_L_lambda_cf_class": length_classification([length], lambda_denoms, lambda_semis),
    }


def checklist_row(
    *,
    case: tuple[int, int, int, int],
    h: int,
    p: int,
    chi_rab: int,
    operational_chi: int,
    common_chi_count: int,
    q_h: int,
    c_values: tuple[int, ...],
    i_h: int,
) -> dict[str, object]:
    n, u_delta, parent_p, parent_q = case
    critical_delta, critical_lengths = endpoint_suffix_min_lengths(c_values, i_h)
    critical_l = critical_lengths[0]
    critical_p = suffix_ones(c_values, i_h, critical_l)
    counts_l = all_window_counts(c_values, critical_l)
    min_count_l = min(counts_l)
    max_count_l = max(counts_l)
    count_i_h = suffix_ones(c_values, i_h, critical_l)
    barrier = reflected_barrier_stats(c_values, i_h, critical_l, critical_p)
    classification = classify_pair(critical_l, sum(c_values), len(c_values))
    delta = LAMBDA_STAR * critical_l - critical_p
    return {
        "n": n,
        "u_delta": u_delta,
        "parent_P": parent_p,
        "parent_Q": parent_q,
        "h": h,
        "p": p,
        "Chi_rab": chi_rab,
        "operational_chi": operational_chi,
        "common_AtoB_chi_count": common_chi_count,
        "q_h": q_h,
        "m": len(c_values),
        "ones": sum(c_values),
        "i_h": i_h,
        "critical_L": critical_l,
        "critical_p": critical_p,
        "critical_lengths_all": compact_ints(critical_lengths, limit=24),
        "critical_pair": f"{critical_l}:{critical_p}",
        "delta": f"{delta:.17g}",
        "mu_i_h": f"{critical_delta:.17g}",
        "delta_matches_mu": int(abs(delta - critical_delta) <= TOL),
        "min_i_N_i_critical_L": min_count_l,
        "max_i_N_i_critical_L": max_count_l,
        "universal_lower_count_pass": int(min_count_l >= critical_p),
        "N_i_h_critical_L": count_i_h,
        "reflected_attainment_pass": int(count_i_h == critical_p),
        "critical_suffix_word": suffix_word(c_values, i_h, critical_l),
        **barrier,
        **classification,
    }


def analyze_case(
    *,
    case: tuple[int, int, int, int],
    h_values: tuple[int, ...],
    writer: StreamingCsvWriter,
) -> list[dict[str, object]]:
    n, u_delta, parent_p, parent_q = case
    p = parent_p + 2
    word = uniform_ab_parity_vector(n, u_delta)
    values = fast_cycle_coordinate_vector(word)
    chi_rab, operational_chi, common_chi_count, scratch = choose_common_chi(
        p=p,
        h_values=h_values,
        word=word,
        values=values,
    )
    print(f"case=({n},{u_delta}) h_count={len(h_values)} scratch={len(scratch)}", flush=True)
    rows: list[dict[str, object]] = []
    for item in scratch:
        h = int(item["h"])
        bits = item["bits"]
        q_h = (p + chi_rab - h) % n
        records = transition_skeleton(bits)
        phase_to_index = {int(record["phase"]): index for index, record in enumerate(records)}
        c_values = tuple(int(record["b_run"]) - 2 for record in records)
        i_h = phase_to_index[q_h]
        row = checklist_row(
            case=case,
            h=h,
            p=p,
            chi_rab=chi_rab,
            operational_chi=operational_chi,
            common_chi_count=common_chi_count,
            q_h=q_h,
            c_values=c_values,
            i_h=i_h,
        )
        rows.append(row)
        writer.write_row(row)
        print(
            "  "
            f"h={h} m={row['m']} critical={row['critical_pair']} "
            f"delta={row['delta']} lower={row['universal_lower_count_pass']} "
            f"attain={row['reflected_attainment_pass']} barrier={row['barrier_pass']}",
            flush=True,
        )
    return rows


def summary_markdown(rows: list[dict[str, object]], *, output_prefix: Path) -> str:
    grouped: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        grouped[(int(row["n"]), int(row["u_delta"]))].append(row)
    lines = [
        "# L2-R28 Theorem Checklist",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        f"Log: [{output_prefix.name}.log]({output_prefix.name}.log)",
        "",
        f"- samples: `{len(rows)}`",
        f"- universal lower count passed: `{sum(int(row['universal_lower_count_pass']) for row in rows)}/{len(rows)}`",
        "- reflected critical attainment passed: "
        f"`{sum(int(row['reflected_attainment_pass']) for row in rows)}/{len(rows)}`",
        f"- reflected affine barrier passed: `{sum(int(row['barrier_pass']) for row in rows)}/{len(rows)}`",
        "",
        "| row | samples | critical pair | lower | attain | barrier | delta | barrier nearest |",
        "|---|---:|---|---:|---:|---:|---:|---|",
    ]
    for key in sorted(grouped):
        group = grouped[key]
        pairs = sorted({str(row["critical_pair"]) for row in group})
        deltas = sorted({str(row["delta"]) for row in group})
        nearest = sorted({str(row["barrier_nearest_pairs"]) for row in group})
        lines.append(
            f"| `{key}` | {len(group)} | {','.join(pairs)} | "
            f"{sum(int(row['universal_lower_count_pass']) for row in group)}/{len(group)} | "
            f"{sum(int(row['reflected_attainment_pass']) for row in group)}/{len(group)} | "
            f"{sum(int(row['barrier_pass']) for row in group)}/{len(group)} | "
            f"{','.join(deltas)} | {', '.join(nearest[:3])} |"
        )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--h-values", default="0")
    parser.add_argument("--max-h", type=int, default=0)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(args.max_h + 1))
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    rows: list[dict[str, object]] = []
    with StreamingCsvWriter(output_csv) as writer:
        for case in parse_cases_spec(args.cases):
            rows.extend(analyze_case(case=case, h_values=h_values, writer=writer))
    output_md.write_text(summary_markdown(rows, output_prefix=args.output_prefix))
    print(f"rows_written={output_csv}", flush=True)
    print(f"summary_written={output_md}", flush=True)


if __name__ == "__main__":
    main()
