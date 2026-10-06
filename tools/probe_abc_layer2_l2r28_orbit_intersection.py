"""Orbit-intersection diagnostics for the L2-R28 Lemma B reduction."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import math
from collections import Counter, defaultdict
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
    convergent_denominators,
    endpoint_suffix_min_lengths,
    suffix_ones,
)
from tools.probe_abc_layer2_l2r28_lemma_a_check import lower_record_pairs
from tools.probe_abc_layer2_l2r28_lemma_b_intercept import (
    DEFAULT_CASES,
    first_failure_taxonomy,
    frac,
    interval_midpoint,
    mechanical_intervals,
)
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values
from tools.probe_abc_layer2_reflected_ab_boundary import fast_cycle_coordinate_vector
from tools.probe_abc_layer2_run_cocycle_dominance import transition_skeleton
from tools.probe_abc_layer2_two_arc_green_frontier import parse_cases_spec

DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/l2r28_orbit_intersection_intermediate_h0_20260706")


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


def fraction_part(num: int, den: int) -> Fraction:
    return Fraction(num % den, den)


def dangerous_lengths(alpha: Fraction, critical_l: int, critical_p: int, m: int) -> tuple[int, ...]:
    lengths: list[int] = []
    for length in range(1, m):
        barrier_floor = math.floor(critical_p + LAMBDA_STAR * (length - critical_l) + TOL)
        alpha_floor = (alpha.numerator * length) // alpha.denominator
        if barrier_floor == alpha_floor:
            lengths.append(length)
    return tuple(lengths)


def shifted_forbidden_arc(alpha: Fraction, length: int) -> tuple[Fraction, Fraction]:
    """Return translated forbidden arc endpoints for beta_i.

    With the convention in the work note, this simplifies to
    ``[0, {L alpha})`` on the circle.
    """
    return Fraction(0), fraction_part(alpha.numerator * length, alpha.denominator)


def orbit_beta(beta_ref: float, alpha: Fraction, cut: int, reflected_cut: int) -> float:
    return frac(beta_ref + (cut - reflected_cut) * float(alpha))


def hits_arc(beta: float, arc: tuple[Fraction, Fraction]) -> bool:
    left, right = arc
    if right == left:
        return False
    if left < right:
        return float(left) - TOL <= beta < float(right) - TOL
    return beta >= float(left) - TOL or beta < float(right) - TOL


def greedy_representation(value: int, bases: tuple[int, ...]) -> str:
    usable = tuple(base for base in bases if 0 < base <= value)
    if value == 0:
        return "0"
    if not usable:
        return str(value)
    remaining = value
    terms: list[str] = []
    for base in sorted(usable, reverse=True):
        digit, remaining = divmod(remaining, base)
        if digit:
            terms.append(f"{digit}*{base}")
    if remaining:
        terms.append(str(remaining))
    return "+".join(terms) if terms else "0"


def lower_record_lengths(max_length: int) -> tuple[int, ...]:
    return tuple(pair.length for pair in lower_record_pairs(max(10000, 20 * max_length)) if pair.length <= max_length)


def cut_hit(
    *,
    c_values: tuple[int, ...],
    cut: int,
    i_h: int,
    beta: float,
    d_lengths: tuple[int, ...],
    alpha: Fraction,
    critical_l: int,
    lr_lengths: tuple[int, ...],
) -> tuple[int | None, int | None, str, str]:
    for length in d_lengths:
        arc = shifted_forbidden_arc(alpha, length)
        if hits_arc(frac(beta), arc):
            return (
                length,
                suffix_ones(c_values, cut, length),
                first_failure_taxonomy(length, critical_l, lr_lengths),
                f"{float(arc[0]):.17g}-{float(arc[1]):.17g}",
            )
    return None, None, "none", ""


def avoiding_cuts_for_lengths(
    *,
    m: int,
    beta_ref: float,
    alpha: Fraction,
    i_h: int,
    lengths: tuple[int, ...],
) -> tuple[int, ...]:
    avoiding: list[int] = []
    arcs = tuple((length, shifted_forbidden_arc(alpha, length)) for length in lengths)
    for cut in range(m):
        beta = orbit_beta(beta_ref, alpha, cut, i_h)
        if all(not hits_arc(beta, arc) for _, arc in arcs):
            avoiding.append(cut)
    return tuple(avoiding)


def first_prefix_generating_target(
    *,
    m: int,
    beta_ref: float,
    alpha: Fraction,
    i_h: int,
    lengths: tuple[int, ...],
    target: tuple[int, ...],
) -> tuple[int, tuple[int, ...]]:
    for index in range(1, len(lengths) + 1):
        prefix = lengths[:index]
        if avoiding_cuts_for_lengths(m=m, beta_ref=beta_ref, alpha=alpha, i_h=i_h, lengths=prefix) == target:
            return index, prefix
    return len(lengths), lengths


def analyze_sample(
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
) -> tuple[dict[str, object], list[dict[str, object]], list[dict[str, object]]]:
    n, u_delta, parent_p, parent_q = case
    m = len(c_values)
    alpha = Fraction(sum(c_values), m)
    _, critical_lengths = endpoint_suffix_min_lengths(c_values, i_h)
    critical_l = critical_lengths[0]
    critical_p = suffix_ones(c_values, i_h, critical_l)
    d_lengths = dangerous_lengths(alpha, critical_l, critical_p, m)
    lr_lengths = lower_record_lengths(m - 1)

    forward_seq = tuple(c_values[(i_h + offset) % m] for offset in range(m))
    beta_ref = interval_midpoint(mechanical_intervals(forward_seq))
    if beta_ref is None:
        raise ValueError(f"could not extract beta interval for ({n},{u_delta}) h={h}")

    arc_rows: list[dict[str, object]] = []
    for length in d_lengths:
        left, right = shifted_forbidden_arc(alpha, length)
        arc_rows.append(
            {
                "n": n,
                "u_delta": u_delta,
                "h": h,
                "m": m,
                "L": length,
                "floor_alpha_L": (alpha.numerator * length) // alpha.denominator,
                "barrier_floor": math.floor(critical_p + LAMBDA_STAR * (length - critical_l) + TOL),
                "frac_alpha_L": f"{float(right):.17g}",
                "arc_left": f"{float(left):.17g}",
                "arc_right": f"{float(right):.17g}",
                "is_lower_record_length": int(length in lr_lengths),
            }
        )

    cut_rows: list[dict[str, object]] = []
    avoiding_cuts: list[int] = []
    taxonomy_counts: Counter[str] = Counter()
    for cut in range(m):
        beta = orbit_beta(beta_ref, alpha, cut, i_h)
        hit_l, hit_count, taxonomy, hit_arc = cut_hit(
            c_values=c_values,
            cut=cut,
            i_h=i_h,
            beta=beta,
            d_lengths=d_lengths,
            alpha=alpha,
            critical_l=critical_l,
            lr_lengths=lr_lengths,
        )
        if hit_l is None:
            avoiding_cuts.append(cut)
        taxonomy_counts[taxonomy] += 1
        cut_rows.append(
            {
                "n": n,
                "u_delta": u_delta,
                "h": h,
                "m": m,
                "cut": cut,
                "is_reflected_cut": int(cut == i_h),
                "beta": f"{beta:.17g}",
                "avoids_all_D": int(hit_l is None),
                "first_forbidden_L": "" if hit_l is None else hit_l,
                "first_forbidden_count": "" if hit_count is None else hit_count,
                "first_forbidden_taxonomy": taxonomy,
                "first_forbidden_arc": hit_arc,
            }
        )

    alpha_cf = continued_fraction(alpha)
    alpha_denoms = tuple(den for den in convergent_denominators(alpha_cf) if den <= m)
    avoiding_tuple = tuple(avoiding_cuts)
    prefix_count, prefix_lengths = first_prefix_generating_target(
        m=m,
        beta_ref=beta_ref,
        alpha=alpha,
        i_h=i_h,
        lengths=d_lengths,
        target=avoiding_tuple,
    )
    lr_avoiding = avoiding_cuts_for_lengths(
        m=m,
        beta_ref=beta_ref,
        alpha=alpha,
        i_h=i_h,
        lengths=lr_lengths,
    )
    lambda_lr_rep = "" if not avoiding_cuts else greedy_representation(avoiding_cuts[0], lr_lengths)
    alpha_ostrowski = "" if not avoiding_cuts else greedy_representation(avoiding_cuts[0], alpha_denoms)
    d_equals_lr = tuple(d_lengths) == lr_lengths
    summary = {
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
        "alpha": f"{float(alpha):.17g}",
        "alpha_cf": compact_ints(alpha_cf, limit=32),
        "alpha_convergent_denominators": compact_ints(alpha_denoms, limit=32),
        "i_h": i_h,
        "beta_i_h": f"{beta_ref:.17g}",
        "critical_L": critical_l,
        "critical_p": critical_p,
        "critical_pair": f"{critical_l}:{critical_p}",
        "D_count": len(d_lengths),
        "D_lengths": compact_ints(d_lengths, limit=80),
        "lower_record_lengths": compact_ints(lr_lengths, limit=80),
        "D_equals_lower_record_lengths": int(d_equals_lr),
        "D_lower_record_overlap_count": sum(1 for length in d_lengths if length in lr_lengths),
        "D_prefix_generates_full_intersection_count": prefix_count,
        "D_prefix_generates_full_intersection_lengths": compact_ints(prefix_lengths, limit=80),
        "lower_record_generated_avoiding_cut_count": len(lr_avoiding),
        "lower_record_generated_avoiding_cuts": compact_ints(lr_avoiding, limit=32),
        "lower_record_generated_same_intersection": int(lr_avoiding == avoiding_tuple),
        "avoiding_cut_count": len(avoiding_cuts),
        "avoiding_cuts": compact_ints(avoiding_cuts, limit=32),
        "unique_avoiding_cut": avoiding_cuts[0] if len(avoiding_cuts) == 1 else "",
        "unique_avoiding_equals_i_h": int(len(avoiding_cuts) == 1 and avoiding_cuts[0] == i_h),
        "unique_avoiding_alpha_ostrowski_greedy": alpha_ostrowski,
        "unique_avoiding_lambda_lower_record_greedy": lambda_lr_rep,
        "first_forbidden_taxonomy_counts": ";".join(f"{key}:{taxonomy_counts[key]}" for key in sorted(taxonomy_counts)),
    }
    return summary, arc_rows, cut_rows


def analyze_case(
    *,
    case: tuple[int, int, int, int],
    h_values: tuple[int, ...],
    row_writer: StreamingCsvWriter,
    arc_writer: StreamingCsvWriter,
    cut_writer: StreamingCsvWriter,
) -> list[dict[str, object]]:
    n, u_delta, parent_p, _ = case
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
    summaries: list[dict[str, object]] = []
    for item in scratch:
        h = int(item["h"])
        bits = item["bits"]
        q_h = (p + chi_rab - h) % n
        records = transition_skeleton(bits)
        phase_to_index = {int(record["phase"]): index for index, record in enumerate(records)}
        c_values = tuple(int(record["b_run"]) - 2 for record in records)
        i_h = phase_to_index[q_h]
        summary, arc_rows, cut_rows = analyze_sample(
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
        summaries.append(summary)
        row_writer.write_row(summary)
        for row in arc_rows:
            arc_writer.write_row(row)
        for row in cut_rows:
            cut_writer.write_row(row)
        print(
            "  "
            f"h={h} m={summary['m']} critical={summary['critical_pair']} "
            f"D={summary['D_count']} avoid={summary['avoiding_cut_count']} "
            f"equals_i_h={summary['unique_avoiding_equals_i_h']}",
            flush=True,
        )
    return summaries


def summary_markdown(rows: list[dict[str, object]], *, output_prefix: Path) -> str:
    grouped: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        grouped[(int(row["n"]), int(row["u_delta"]))].append(row)
    lines = [
        "# L2-R28 Orbit-Intersection Diagnostic",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        f"Arcs: [{output_prefix.name}_arcs.csv]({output_prefix.name}_arcs.csv)",
        f"Cuts: [{output_prefix.name}_cuts.csv]({output_prefix.name}_cuts.csv)",
        f"Log: [{output_prefix.name}.log]({output_prefix.name}.log)",
        "",
        f"- samples: `{len(rows)}`",
        "- unique avoiding cut equals reflected cut: "
        f"`{sum(int(row['unique_avoiding_equals_i_h']) for row in rows)}/{len(rows)}`",
        "- D equals lower-record lengths: "
        f"`{sum(int(row['D_equals_lower_record_lengths']) for row in rows)}/{len(rows)}`",
        "",
        "| row | critical | D count | avoiding | equals i_h | D/LR overlap |",
        "|---|---|---:|---|---:|---:|",
    ]
    for key in sorted(grouped):
        group = grouped[key]
        for row in group:
            lines.append(
                f"| `{key}` | {row['critical_pair']} | {row['D_count']} | "
                f"{row['avoiding_cuts']} | {row['unique_avoiding_equals_i_h']} | "
                f"{row['D_lower_record_overlap_count']}/{row['D_count']} |"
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
    rows_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    arcs_csv = args.output_prefix.parent / f"{args.output_prefix.name}_arcs.csv"
    cuts_csv = args.output_prefix.parent / f"{args.output_prefix.name}_cuts.csv"
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    summaries: list[dict[str, object]] = []
    with (
        StreamingCsvWriter(rows_csv) as row_writer,
        StreamingCsvWriter(arcs_csv) as arc_writer,
        StreamingCsvWriter(cuts_csv) as cut_writer,
    ):
        for case in parse_cases_spec(args.cases):
            summaries.extend(
                analyze_case(
                    case=case,
                    h_values=h_values,
                    row_writer=row_writer,
                    arc_writer=arc_writer,
                    cut_writer=cut_writer,
                )
            )
    summary_md.write_text(summary_markdown(summaries, output_prefix=args.output_prefix))
    print(f"rows_written={rows_csv}", flush=True)
    print(f"arcs_written={arcs_csv}", flush=True)
    print(f"cuts_written={cuts_csv}", flush=True)
    print(f"summary_written={summary_md}", flush=True)


if __name__ == "__main__":
    main()
