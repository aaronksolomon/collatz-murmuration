"""Compact L2-R28 critical-window census."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict, deque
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
    binary_window,
    compact_ints,
    continued_fraction,
    continued_fraction_float,
    convergent_denominators,
    cyclic_distance,
    endpoint_suffix_min_lengths,
    length_classification,
    lifted_centered_values,
    primitive_period,
    semiconvergent_denominators,
    suffix_ones,
    suffix_words_text,
)
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values
from tools.probe_abc_layer2_reflected_ab_boundary import fast_cycle_coordinate_vector
from tools.probe_abc_layer2_run_cocycle_dominance import transition_skeleton
from tools.probe_abc_layer2_two_arc_green_frontier import parse_cases_spec

DEFAULT_CASES = "1997:1259:84:53,3929:2477:84:53,7205:4545:84:53"
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/l2r28_critical_window_census_20260706")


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


def all_cut_suffix_minima(c_lift: list[float], period: int) -> list[tuple[float, int]]:
    minima: list[tuple[float, int]] = []
    candidates: deque[int] = deque()
    right = 0
    for endpoint in range(period):
        left = endpoint + 1
        new_right = endpoint + period - 1
        while right < new_right:
            right += 1
            while candidates and c_lift[candidates[-1]] >= c_lift[right] - TOL:
                candidates.pop()
            candidates.append(right)
        while candidates and candidates[0] < left:
            candidates.popleft()
        start = candidates[0]
        minima.append((c_lift[start] - c_lift[endpoint + period], endpoint + period - start))
    return minima


def row_for_sample(
    *,
    n: int,
    u_delta: int,
    parent_p: int,
    parent_q: int,
    h: int,
    p: int,
    chi_rab: int,
    operational_chi: int,
    common_chi_count: int,
    q_h: int,
    c_values: tuple[int, ...],
    i_h: int,
) -> dict[str, object]:
    m = len(c_values)
    c_lift = lifted_centered_values(c_values)
    i_min = min(range(m), key=lambda index: (c_lift[index], index))
    mu_h, min_lengths = endpoint_suffix_min_lengths(c_values, i_h)
    all_minima = all_cut_suffix_minima(c_lift, m)
    rank = 1 + sum(1 for value, _ in all_minima if value > mu_h + TOL)
    tie_cuts = [index for index, (value, _) in enumerate(all_minima) if abs(value - mu_h) <= TOL]
    max_mu = max(value for value, _ in all_minima)
    max_cuts = [index for index, (value, _) in enumerate(all_minima) if abs(value - max_mu) <= TOL]
    slope_cf = continued_fraction(Fraction(sum(c_values), m))
    slope_denoms = convergent_denominators(slope_cf)
    slope_semis = semiconvergent_denominators(slope_cf)
    lambda_cf = continued_fraction_float(LAMBDA_STAR)
    lambda_denoms = convergent_denominators(lambda_cf)
    lambda_semis = semiconvergent_denominators(lambda_cf)
    min_pairs = ";".join(f"{length}:{suffix_ones(c_values, i_h, length)}" for length in min_lengths)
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
        "m": m,
        "ones": sum(c_values),
        "slope_k_over_m": f"{sum(c_values) / m:.12g}",
        "lambda_star": f"{LAMBDA_STAR:.17g}",
        "primitive_period": primitive_period(c_values),
        "i_h": i_h,
        "i_min": i_min,
        "dist_i_h_to_i_min": cyclic_distance(i_h, i_min, m),
        "mu_i_h": f"{mu_h:.17g}",
        "mu_rank": rank,
        "is_maximizer": int(rank == 1),
        "max_mu": f"{max_mu:.17g}",
        "gap_to_max_mu": f"{max_mu - mu_h:.17g}",
        "maximizer_count": len(max_cuts),
        "tie_count_at_mu_i_h": len(tie_cuts),
        "tie_cut_preview": compact_ints(tie_cuts, limit=24),
        "critical_lengths": compact_ints(min_lengths, limit=24),
        "critical_pairs": min_pairs,
        "critical_words": suffix_words_text(c_values, i_h, min_lengths, limit=3),
        "critical_length_slope_cf_class": length_classification(min_lengths, slope_denoms, slope_semis),
        "critical_length_lambda_cf_class": length_classification(min_lengths, lambda_denoms, lambda_semis),
        "slope_cf_terms": compact_ints(slope_cf, limit=20),
        "slope_cf_denominators": compact_ints(slope_denoms, limit=20),
        "lambda_cf_terms": compact_ints(lambda_cf, limit=20),
        "lambda_cf_denominators": compact_ints(lambda_denoms, limit=20),
        "i_h_window_c": binary_window(c_values, i_h, radius=10),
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
        if q_h not in phase_to_index:
            raise ValueError(f"reflected phase {q_h} is not an A->B transition for ({n},{u_delta}) h={h}")
        c_values = tuple(int(record["b_run"]) - 2 for record in records)
        i_h = phase_to_index[q_h]
        row = row_for_sample(
            n=n,
            u_delta=u_delta,
            parent_p=parent_p,
            parent_q=parent_q,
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
            f"h={h} m={row['m']} i_h={i_h} mu={row['mu_i_h']} "
            f"rank={row['mu_rank']} max_count={row['maximizer_count']} "
            f"critical={row['critical_pairs']}",
            flush=True,
        )
    return rows


def summary_markdown(rows: list[dict[str, object]], *, output_prefix: Path) -> str:
    grouped: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        grouped[(int(row["n"]), int(row["u_delta"]))].append(row)
    lines = [
        "# L2-R28 Critical-Window Census",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        f"Log: [{output_prefix.name}.log]({output_prefix.name}.log)",
        "",
        f"- samples: `{len(rows)}`",
        f"- rank-1 reflected cuts: `{sum(int(row['is_maximizer']) for row in rows)}/{len(rows)}`",
        "",
        "| row | samples | rank-1 | critical pairs | maximizer count range | mu range |",
        "|---|---:|---:|---|---|---|",
    ]
    for key in sorted(grouped):
        group = grouped[key]
        max_counts = [int(row["maximizer_count"]) for row in group]
        mus = [float(row["mu_i_h"]) for row in group]
        pairs = Counter(str(row["critical_pairs"]) for row in group)
        pair_text = "; ".join(f"{pair}:{count}" for pair, count in pairs.most_common())
        lines.append(
            f"| `{key}` | {len(group)} | "
            f"{sum(int(row['is_maximizer']) for row in group)}/{len(group)} | "
            f"{pair_text} | {min(max_counts)}..{max(max_counts)} | "
            f"{min(mus):.12g}..{max(mus):.12g} |"
        )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--h-values", default="")
    parser.add_argument("--max-h", type=int, default=64)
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
