"""Lemma B reflected-intercept diagnostics for L2-R28."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import math
from collections import defaultdict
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
    endpoint_suffix_min_lengths,
    suffix_ones,
    suffix_word,
)
from tools.probe_abc_layer2_l2r28_lemma_a_check import lower_record_pairs
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values
from tools.probe_abc_layer2_reflected_ab_boundary import fast_cycle_coordinate_vector
from tools.probe_abc_layer2_run_cocycle_dominance import transition_skeleton
from tools.probe_abc_layer2_two_arc_green_frontier import parse_cases_spec

DEFAULT_CASES = (
    "46:29:19:12,"
    "65:41:19:12,"
    "149:94:84:53,"
    "233:147:84:53,"
    "317:200:84:53,"
    "401:253:84:53,"
    "485:306:84:53,"
    "1539:971:1054:665,"
    "2593:1636:1054:665,"
    "3647:2301:1054:665,"
    "4701:2966:1054:665,"
    "5755:3631:1054:665,"
    "6809:4296:1054:665,"
    "7863:4961:1054:665,"
    "8917:5626:1054:665,"
    "9971:6291:1054:665,"
    "11025:6956:1054:665,"
    "12079:7621:1054:665,"
    "13133:8286:1054:665,"
    "14187:8951:1054:665,"
    "15241:9616:1054:665,"
    "16295:10281:1054:665,"
    "17349:10946:1054:665,"
    "18403:11611:1054:665,"
    "19457:12276:1054:665,"
    "20511:12941:1054:665,"
    "21565:13606:1054:665"
)
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/l2r28_lemma_b_intercept_intermediate_h0_20260706")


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


def frac(value: float) -> float:
    return value - math.floor(value)


def circle_distance_to_zero(value: float) -> float:
    value = frac(value)
    return min(value, 1 - value)


def mechanical_word(seq: tuple[int, ...], beta: float, alpha: float) -> tuple[int, ...]:
    threshold = 1 - alpha
    return tuple(int(frac(beta + index * alpha) >= threshold) for index in range(len(seq)))


def mechanical_intervals(seq: tuple[int, ...]) -> list[tuple[float, float]]:
    m = len(seq)
    alpha = sum(seq) / m
    boundaries = {0.0, 1.0}
    for index in range(m):
        boundaries.add(frac(-index * alpha))
        boundaries.add(frac(1 - alpha - index * alpha))
    ordered = sorted(boundaries)
    intervals: list[tuple[float, float]] = []
    for left, right in zip(ordered, ordered[1:]):
        if right - left <= 1e-14:
            continue
        midpoint = (left + right) / 2
        if mechanical_word(seq, midpoint, alpha) == seq:
            intervals.append((left, right))
    return intervals


def interval_text(intervals: list[tuple[float, float]], *, limit: int = 4) -> str:
    shown = intervals[:limit]
    text = ";".join(f"{left:.12g}-{right:.12g}" for left, right in shown)
    if len(intervals) > limit:
        text += f";...;count={len(intervals)}"
    return text


def interval_midpoint(intervals: list[tuple[float, float]]) -> float | None:
    if not intervals:
        return None
    left, right = intervals[0]
    return frac((left + right) / 2)


def interval_boundary_stats(intervals: list[tuple[float, float]], alpha: float, critical_l: int) -> dict[str, object]:
    if not intervals:
        return {
            "beta_interval_count": 0,
            "beta_intervals": "",
            "beta_center_plus_Lalpha_dist0": "",
            "beta_center_minus_Lalpha_dist0": "",
            "beta_center_plus_Lalpha_dist_threshold": "",
            "beta_center_minus_Lalpha_dist_threshold": "",
        }
    left, right = intervals[0]
    center = (left + right) / 2
    threshold = 1 - alpha
    plus = frac(center + critical_l * alpha)
    minus = frac(center - critical_l * alpha)
    return {
        "beta_interval_count": len(intervals),
        "beta_intervals": interval_text(intervals),
        "beta_center_plus_Lalpha_dist0": f"{circle_distance_to_zero(plus):.12g}",
        "beta_center_minus_Lalpha_dist0": f"{circle_distance_to_zero(minus):.12g}",
        "beta_center_plus_Lalpha_dist_threshold": f"{abs(plus - threshold):.12g}",
        "beta_center_minus_Lalpha_dist_threshold": f"{abs(minus - threshold):.12g}",
    }


def lower_record_lengths(max_length: int) -> tuple[int, ...]:
    return tuple(pair.length for pair in lower_record_pairs(max(10000, 20 * max_length)) if pair.length <= max_length)


def first_failure_taxonomy(length: int | None, critical_l: int, record_lengths: tuple[int, ...]) -> str:
    if length is None:
        return "none"
    if length == critical_l:
        return "active_lower_record"
    if length in record_lengths:
        index = record_lengths.index(length)
        active_index = record_lengths.index(critical_l) if critical_l in record_lengths else -1
        if index == active_index - 1:
            return "previous_lower_record"
        if index == active_index + 1:
            return "next_lower_record"
        return "other_lower_record"
    if length < critical_l:
        return "short_local_heavy_factor"
    return "other"


def barrier_profile_for_cut(
    c_values: tuple[int, ...],
    cut: int,
    critical_l: int,
    critical_p: int,
    *,
    lengths: tuple[int, ...] | None = None,
) -> tuple[float, list[int], list[str]]:
    values: list[tuple[float, int, int]] = []
    checked_lengths = lengths if lengths is not None else tuple(range(1, len(c_values)))
    for length in checked_lengths:
        count = suffix_ones(c_values, cut, length)
        excess = count - critical_p - LAMBDA_STAR * (length - critical_l)
        values.append((excess, length, count))
    max_excess = max(value for value, _, _ in values)
    equality_lengths = [length for value, length, _ in values if abs(value) <= TOL]
    nearest_pairs = [f"{length}:{count}" for value, length, count in values if abs(value - max_excess) <= TOL]
    return max_excess, equality_lengths, nearest_pairs


def first_failure_for_cut(
    c_values: tuple[int, ...],
    cut: int,
    critical_l: int,
    critical_p: int,
    *,
    lengths: tuple[int, ...] | None = None,
) -> tuple[int | None, int | None, float | None]:
    checked_lengths = lengths if lengths is not None else tuple(range(1, len(c_values)))
    failures: list[tuple[int, int, float]] = []
    for length in checked_lengths:
        count = suffix_ones(c_values, cut, length)
        excess = count - critical_p - LAMBDA_STAR * (length - critical_l)
        if excess > TOL:
            failures.append((length, count, excess))
    if not failures:
        return None, None, None
    return min(failures, key=lambda item: item[0])


def class_arcs(cuts: list[int], m: int) -> str:
    if not cuts:
        return ""
    cut_set = set(cuts)
    if len(cuts) == m:
        return f"0-{m - 1}:len{m}"
    starts = [cut for cut in cuts if (cut - 1) % m not in cut_set]
    arcs: list[str] = []
    for start in starts:
        current = start
        length = 1
        while (current + 1) % m in cut_set:
            current = (current + 1) % m
            length += 1
        arcs.append(f"{start}-{current}:len{length}")
    return ";".join(arcs)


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
    alpha = sum(c_values) / m
    _, critical_lengths = endpoint_suffix_min_lengths(c_values, i_h)
    critical_l = critical_lengths[0]
    critical_p = suffix_ones(c_values, i_h, critical_l)
    class_rows: list[dict[str, object]] = []
    cut_rows: list[dict[str, object]] = []
    barrier_cuts: list[int] = []
    lower_record_barrier_cuts: list[int] = []
    max_excesses: list[float] = []
    record_lengths = lower_record_lengths(m - 1)
    forward_seq = tuple(c_values[(i_h + offset) % m] for offset in range(m))
    suffix_seq = tuple(c_values[(i_h - 1 - offset) % m] for offset in range(m))
    forward_intervals = mechanical_intervals(forward_seq)
    suffix_intervals = mechanical_intervals(suffix_seq)
    forward_beta_i_h = interval_midpoint(forward_intervals)
    suffix_beta_i_h = interval_midpoint(suffix_intervals)
    for cut in range(m):
        max_excess, equality_lengths, nearest_pairs = barrier_profile_for_cut(c_values, cut, critical_l, critical_p)
        lr_max_excess, lr_equality_lengths, lr_nearest_pairs = barrier_profile_for_cut(
            c_values,
            cut,
            critical_l,
            critical_p,
            lengths=record_lengths,
        )
        first_fail_l, first_fail_count, first_fail_excess = first_failure_for_cut(
            c_values,
            cut,
            critical_l,
            critical_p,
        )
        max_excesses.append(max_excess)
        if lr_max_excess <= TOL:
            lower_record_barrier_cuts.append(cut)
        forward_beta = "" if forward_beta_i_h is None else f"{frac(forward_beta_i_h + (cut - i_h) * alpha):.17g}"
        suffix_beta = "" if suffix_beta_i_h is None else f"{frac(suffix_beta_i_h - (cut - i_h) * alpha):.17g}"
        taxonomy = first_failure_taxonomy(first_fail_l, critical_l, record_lengths)
        cut_rows.append(
            {
                "n": n,
                "u_delta": u_delta,
                "h": h,
                "m": m,
                "cut": cut,
                "is_reflected_cut": int(cut == i_h),
                "forward_beta": forward_beta,
                "suffix_beta": suffix_beta,
                "M_i": f"{max_excess:.17g}",
                "lower_record_M_i": f"{lr_max_excess:.17g}",
                "barrier_pass": int(max_excess <= TOL),
                "lower_record_barrier_pass": int(lr_max_excess <= TOL),
                "first_fail_L": "" if first_fail_l is None else first_fail_l,
                "first_fail_count": "" if first_fail_count is None else first_fail_count,
                "first_fail_excess": "" if first_fail_excess is None else f"{first_fail_excess:.17g}",
                "first_fail_taxonomy": taxonomy,
                "equality_lengths": compact_ints(equality_lengths, limit=24),
                "lower_record_equality_lengths": compact_ints(lr_equality_lengths, limit=24),
                "nearest_pairs": ";".join(nearest_pairs[:24])
                + (f";...;count={len(nearest_pairs)}" if len(nearest_pairs) > 24 else ""),
                "lower_record_nearest_pairs": ";".join(lr_nearest_pairs[:24])
                + (f";...;count={len(lr_nearest_pairs)}" if len(lr_nearest_pairs) > 24 else ""),
                "cut_window_c": binary_window(c_values, cut, radius=10),
            }
        )
        if max_excess <= TOL:
            barrier_cuts.append(cut)
            class_rows.append(
                {
                    "n": n,
                    "u_delta": u_delta,
                    "h": h,
                    "m": m,
                    "cut": cut,
                    "is_reflected_cut": int(cut == i_h),
                    "M_i": f"{max_excess:.17g}",
                    "equality_lengths": compact_ints(equality_lengths, limit=24),
                    "nearest_pairs": ";".join(nearest_pairs[:24])
                    + (f";...;count={len(nearest_pairs)}" if len(nearest_pairs) > 24 else ""),
                    "cut_window_c": binary_window(c_values, cut, radius=10),
                }
            )
    reflected_excess, reflected_eq_lengths, reflected_nearest_pairs = barrier_profile_for_cut(
        c_values, i_h, critical_l, critical_p
    )
    forward_stats = {f"forward_{key}": value for key, value in interval_boundary_stats(
        forward_intervals, alpha, critical_l
    ).items()}
    suffix_stats = {f"suffix_{key}": value for key, value in interval_boundary_stats(
        suffix_intervals, alpha, critical_l
    ).items()}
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
        "alpha": f"{alpha:.17g}",
        "i_h": i_h,
        "critical_L": critical_l,
        "critical_p": critical_p,
        "critical_pair": f"{critical_l}:{critical_p}",
        "M_i_h": f"{reflected_excess:.17g}",
        "reflected_barrier_pass": int(reflected_excess <= TOL),
        "reflected_equality_lengths": compact_ints(reflected_eq_lengths, limit=24),
        "reflected_nearest_pairs": ";".join(reflected_nearest_pairs[:24])
        + (f";...;count={len(reflected_nearest_pairs)}" if len(reflected_nearest_pairs) > 24 else ""),
        "barrier_class_count": len(barrier_cuts),
        "barrier_class_contains_i_h": int(i_h in barrier_cuts),
        "barrier_class_cut_preview": compact_ints(barrier_cuts, limit=24),
        "barrier_class_arcs": class_arcs(barrier_cuts, m),
        "lower_record_lengths": compact_ints(record_lengths, limit=40),
        "lower_record_barrier_class_count": len(lower_record_barrier_cuts),
        "lower_record_barrier_contains_i_h": int(i_h in lower_record_barrier_cuts),
        "lower_record_barrier_cut_preview": compact_ints(lower_record_barrier_cuts, limit=24),
        "lower_record_only_matches_full_class": int(set(lower_record_barrier_cuts) == set(barrier_cuts)),
        "global_min_M": f"{min(max_excesses):.17g}",
        "global_max_M": f"{max(max_excesses):.17g}",
        "critical_suffix_word": suffix_word(c_values, i_h, critical_l),
        "critical_factor_class": "light_lower_record_factor",
        "i_h_window_c": binary_window(c_values, i_h, radius=12),
        **forward_stats,
        **suffix_stats,
    }
    return summary, class_rows, cut_rows


def analyze_case(
    *,
    case: tuple[int, int, int, int],
    h_values: tuple[int, ...],
    summary_writer: StreamingCsvWriter,
    class_writer: StreamingCsvWriter,
    cut_writer: StreamingCsvWriter,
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
    summaries: list[dict[str, object]] = []
    for item in scratch:
        h = int(item["h"])
        bits = item["bits"]
        q_h = (p + chi_rab - h) % n
        records = transition_skeleton(bits)
        phase_to_index = {int(record["phase"]): index for index, record in enumerate(records)}
        c_values = tuple(int(record["b_run"]) - 2 for record in records)
        i_h = phase_to_index[q_h]
        summary, class_rows, cut_rows = analyze_sample(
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
        summary_writer.write_row(summary)
        for row in class_rows:
            class_writer.write_row(row)
        for row in cut_rows:
            cut_writer.write_row(row)
        print(
            "  "
            f"h={h} m={summary['m']} critical={summary['critical_pair']} "
            f"M_h={summary['M_i_h']} class={summary['barrier_class_count']} "
            f"contains={summary['barrier_class_contains_i_h']} "
            f"eq={summary['reflected_equality_lengths']}",
            flush=True,
        )
    return summaries


def summary_markdown(rows: list[dict[str, object]], *, output_prefix: Path) -> str:
    grouped: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        grouped[(int(row["n"]), int(row["u_delta"]))].append(row)
    lines = [
        "# L2-R28 Lemma B Intercept Diagnostic",
        "",
        f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
        f"Barrier class: [{output_prefix.name}_barrier_class.csv]({output_prefix.name}_barrier_class.csv)",
        f"Cut table: [{output_prefix.name}_cuts.csv]({output_prefix.name}_cuts.csv)",
        "",
        f"- samples: `{len(rows)}`",
        f"- reflected barrier passed: `{sum(int(row['reflected_barrier_pass']) for row in rows)}/{len(rows)}`",
        "- reflected cut in barrier class: "
        f"`{sum(int(row['barrier_class_contains_i_h']) for row in rows)}/{len(rows)}`",
        "- lower-record-only class equals full class: "
        f"`{sum(int(row['lower_record_only_matches_full_class']) for row in rows)}/{len(rows)}`",
        "",
        "| row | samples | critical | class count | LR class | LR=full | equality | forward beta | suffix beta |",
        "|---|---:|---|---|---|---:|---|---:|---:|",
    ]
    for key in sorted(grouped):
        group = grouped[key]
        critical = sorted({str(row["critical_pair"]) for row in group})
        class_counts = sorted({int(row["barrier_class_count"]) for row in group})
        lr_class_counts = sorted({int(row["lower_record_barrier_class_count"]) for row in group})
        lr_matches = sum(int(row["lower_record_only_matches_full_class"]) for row in group)
        eqs = sorted({str(row["reflected_equality_lengths"]) for row in group})
        forward_counts = sorted({str(row["forward_beta_interval_count"]) for row in group})
        suffix_counts = sorted({str(row["suffix_beta_interval_count"]) for row in group})
        lines.append(
            f"| `{key}` | {len(group)} | {','.join(critical)} | "
            f"{class_counts[0]}..{class_counts[-1]} | {lr_class_counts[0]}..{lr_class_counts[-1]} | "
            f"{lr_matches}/{len(group)} | {', '.join(eqs[:4])} | "
            f"{','.join(forward_counts)} | {','.join(suffix_counts)} |"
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
    class_csv = args.output_prefix.parent / f"{args.output_prefix.name}_barrier_class.csv"
    cuts_csv = args.output_prefix.parent / f"{args.output_prefix.name}_cuts.csv"
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    summaries: list[dict[str, object]] = []
    with (
        StreamingCsvWriter(rows_csv) as summary_writer,
        StreamingCsvWriter(class_csv) as class_writer,
        StreamingCsvWriter(cuts_csv) as cut_writer,
    ):
        for case in parse_cases_spec(args.cases):
            summaries.extend(
                analyze_case(
                    case=case,
                    h_values=h_values,
                    summary_writer=summary_writer,
                    class_writer=class_writer,
                    cut_writer=cut_writer,
                )
            )
    summary_md.write_text(summary_markdown(summaries, output_prefix=args.output_prefix))
    print(f"rows_written={rows_csv}", flush=True)
    print(f"barrier_class_written={class_csv}", flush=True)
    print(f"cuts_written={cuts_csv}", flush=True)
    print(f"summary_written={summary_md}", flush=True)


if __name__ == "__main__":
    main()
