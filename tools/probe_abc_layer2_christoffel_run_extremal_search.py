"""Adversarial Christoffel run-skeleton search for ABC Layer 2."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import math
from collections import Counter
from math import gcd
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows
from tools.probe_abc_layer2_forward_interval_gap import choose_common_chi
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values
from tools.probe_abc_layer2_reflected_ab_boundary import fast_cycle_coordinate_vector
from tools.probe_abc_layer2_run_cocycle_dominance import transition_skeleton
from tools.probe_abc_layer2_two_arc_green_frontier import parse_cases_spec

DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/christoffel_run_extremal_search_20260705")
RHO_STAR = math.log(4 / 3) / math.log(9 / 8)


def parse_pairs(text: str) -> tuple[tuple[int, int], ...]:
    if not text.strip():
        return ()
    pairs: list[tuple[int, int]] = []
    for part in text.split(","):
        left, right = part.split(":")
        pairs.append((int(left), int(right)))
    return tuple(pairs)


def generated_pairs(*, max_total: int, min_run_ratio: float, max_run_ratio: float) -> tuple[tuple[int, int], ...]:
    pairs: list[tuple[int, int]] = []
    for total in range(2, max_total + 1):
        for n_b in range(1, total):
            n_a = total - n_b
            if gcd(n_a, n_b) != 1:
                continue
            run_ratio = n_b / n_a
            if min_run_ratio <= run_ratio < max_run_ratio:
                pairs.append((n_a, n_b))
    return tuple(pairs)


def lower_christoffel_word(n_a: int, n_b: int) -> tuple[int, ...]:
    total = n_a + n_b
    return tuple(((index + 1) * n_b // total) - (index * n_b // total) for index in range(total))


def a_to_b_cuts(word: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(index for index, bit in enumerate(word) if bit == 1 and word[index - 1] == 0)


def local_context(word: tuple[int, ...], phase: int, *, radius: int = 4) -> str:
    total = len(word)
    letters = {0: "A", 1: "B"}
    return "".join(letters[word[(phase + offset) % total]] for offset in range(-radius, radius + 1))


def window_text(word: tuple[int, ...], phase: int, *, length: int) -> str:
    total = len(word)
    letters = {0: "A", 1: "B"}
    left = length // 2
    return "".join(letters[word[(phase + offset) % total]] for offset in range(-left, length - left))


def run_skeleton(word: tuple[int, ...]) -> tuple[dict[str, int | str], ...]:
    records: list[dict[str, int | str]] = []
    for phase in a_to_b_cuts(word):
        total = len(word)
        b_run = 0
        while b_run < total and word[(phase + b_run) % total] == 1:
            b_run += 1
        a_run = 0
        while a_run < total and word[(phase + b_run + a_run) % total] == 0:
            a_run += 1
        records.append(
            {
                "phase": phase,
                "b_run": b_run,
                "a_run": a_run,
                "local_context": local_context(word, phase),
            }
        )
    return tuple(records)


def root_margin(records: tuple[dict[str, int | str], ...], root: int) -> dict[str, object]:
    total_a = sum(int(record["a_run"]) for record in records)
    total_b = sum(int(record["b_run"]) for record in records)
    terminal = total_b - RHO_STAR * total_a
    prefix_a = 0
    prefix_b = 0
    min_margin = math.inf
    min_t = 0
    equality_ts: list[int] = []
    for t in range(1, len(records)):
        record = records[(root + t - 1) % len(records)]
        prefix_a += int(record["a_run"])
        prefix_b += int(record["b_run"])
        margin = (prefix_b - RHO_STAR * prefix_a) - terminal
        if margin < min_margin:
            min_margin = margin
            min_t = t
        if abs(margin) <= 1e-12:
            equality_ts.append(t)
    return {
        "min_margin": min_margin,
        "min_t": min_t,
        "endpoint_success": int(min_margin > 1e-12),
        "endpoint_equality": int(bool(equality_ts)),
        "equality_t": ",".join(str(value) for value in equality_ts),
    }


def analyze_pair(n_a: int, n_b: int) -> tuple[dict[str, object], list[dict[str, object]]]:
    word = lower_christoffel_word(n_a, n_b)
    records = run_skeleton(word)
    total_a = sum(int(record["a_run"]) for record in records)
    total_b = sum(int(record["b_run"]) for record in records)
    root_rows: list[dict[str, object]] = []
    success_roots: list[int] = []
    equality_roots: list[int] = []
    min_margin = math.inf
    min_margin_root = 0
    min_margin_t = 0
    context_counts: Counter[str] = Counter()
    for root, record in enumerate(records):
        stats = root_margin(records, root)
        context = str(record["local_context"])
        context_counts[context] += 1
        if int(stats["endpoint_success"]):
            success_roots.append(root)
        if int(stats["endpoint_equality"]):
            equality_roots.append(root)
        if float(stats["min_margin"]) < min_margin:
            min_margin = float(stats["min_margin"])
            min_margin_root = root
            min_margin_t = int(stats["min_t"])
        root_rows.append(
            {
                "N_A": n_a,
                "N_B": n_b,
                "N": n_a + n_b,
                "root": root,
                "phase": record["phase"],
                "b_root": record["b_run"],
                "a_root": record["a_run"],
                "local_context": context,
                "window_15": window_text(word, int(record["phase"]), length=15),
                "window_21": window_text(word, int(record["phase"]), length=21),
                "min_margin": f"{float(stats['min_margin']):.12g}",
                "min_t": stats["min_t"],
                "endpoint_success": stats["endpoint_success"],
                "endpoint_equality": stats["endpoint_equality"],
                "equality_t": stats["equality_t"],
            }
        )
    context_summary = ";".join(f"{context}:{context_counts[context]}" for context in sorted(context_counts))
    word_row = {
        "N_A": n_a,
        "N_B": n_b,
        "N": n_a + n_b,
        "gcd": gcd(n_a, n_b),
        "AB_slope_NB_over_N": f"{n_b / (n_a + n_b):.12g}",
        "rho_run_NB_over_NA": f"{n_b / n_a:.12g}",
        "rho_star": f"{RHO_STAR:.12g}",
        "rho_run_lt_rho_star": int(n_b / n_a < RHO_STAR),
        "m": len(records),
        "A_m": total_a,
        "B_m": total_b,
        "root_count": len(records),
        "success_root_count": len(success_roots),
        "success_roots": ",".join(str(value) for value in success_roots),
        "equality_root_count": len(equality_roots),
        "equality_roots": ",".join(str(value) for value in equality_roots),
        "failing_root_count": len(records) - len(success_roots),
        "any_success": int(bool(success_roots)),
        "all_success": int(len(success_roots) == len(records)),
        "best_min_margin": f"{max(float(row['min_margin']) for row in root_rows):.12g}" if root_rows else "",
        "worst_min_margin": f"{min_margin:.12g}",
        "worst_min_margin_root": min_margin_root,
        "worst_min_margin_t": min_margin_t,
        "local_context_counts": context_summary,
        "run_pair_sequence": " ".join(f"B{record['b_run']}A{record['a_run']}" for record in records),
    }
    return word_row, root_rows


def margin_rank(records: tuple[dict[str, int | str], ...], root: int) -> tuple[int, list[dict[str, object]]]:
    ranked = []
    for index in range(len(records)):
        stats = root_margin(records, index)
        ranked.append(
            {
                "root": index,
                "min_margin": float(stats["min_margin"]),
                "endpoint_success": int(stats["endpoint_success"]),
            }
        )
    ranked.sort(key=lambda row: (-float(row["min_margin"]), int(row["root"])))
    for rank, row in enumerate(ranked, start=1):
        if int(row["root"]) == root:
            return rank, ranked
    raise ValueError(f"root {root} not found")


def build_observed_rows(
    *,
    cases: tuple[tuple[int, int, int, int], ...],
    h_values: tuple[int, ...],
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for case in cases:
        n, u_defect, parent_p, parent_q = case
        p = parent_p + 2
        word = uniform_ab_parity_vector(n, u_defect)
        values = fast_cycle_coordinate_vector(word)
        chi_rab, operational_chi, common_chi_count, scratch = choose_common_chi(
            p=p,
            h_values=h_values,
            word=word,
            values=values,
        )
        print(f"observed case={n}:{u_defect} h_count={len(h_values)}", flush=True)
        for item in scratch:
            h = int(item["h"])
            q_h = (p + chi_rab - h) % n
            bits = item["bits"]
            records = transition_skeleton(bits)
            phase_to_index = {int(record["phase"]): index for index, record in enumerate(records)}
            reflected_root = phase_to_index[q_h]
            stats = root_margin(records, reflected_root)
            rank, ranked = margin_rank(records, reflected_root)
            success_roots = [int(row["root"]) for row in ranked if int(row["endpoint_success"])]
            reflected_success = int(reflected_root in success_roots)
            rows.append(
                {
                    "n": n,
                    "u": u_defect,
                    "parent_P": parent_p,
                    "parent_Q": parent_q,
                    "h": h,
                    "p": p,
                    "Chi_rab": chi_rab,
                    "operational_chi": operational_chi,
                    "common_AtoB_chi_count": common_chi_count,
                    "q_h": q_h,
                    "m": len(records),
                    "reflected_root": reflected_root,
                    "reflected_phase": q_h,
                    "reflected_local_context": local_context(bits, q_h),
                    "reflected_window_15": window_text(bits, q_h, length=15),
                    "reflected_window_21": window_text(bits, q_h, length=21),
                    "reflected_min_margin": f"{float(stats['min_margin']):.12g}",
                    "reflected_min_t": stats["min_t"],
                    "reflected_endpoint_success": reflected_success,
                    "success_root_count": len(success_roots),
                    "root_count": len(records),
                    "reflected_margin_rank": rank,
                    "best_margin": f"{float(ranked[0]['min_margin']):.12g}",
                    "success_roots": ",".join(str(value) for value in success_roots),
                }
            )
            print(
                "  "
                f"h={h} q_h={q_h} root={reflected_root} "
                f"success={reflected_success} rank={rank}/{len(records)} "
                f"margin={float(stats['min_margin']):.12g}",
                flush=True,
            )
    return rows


def summary_markdown(
    word_rows: list[dict[str, object]],
    root_rows: list[dict[str, object]],
    observed_rows: list[dict[str, object]],
    *,
    output_prefix: Path,
) -> str:
    success_words = sum(int(row["any_success"]) for row in word_rows)
    all_success_words = sum(int(row["all_success"]) for row in word_rows)
    total_success_roots = sum(int(row["endpoint_success"]) for row in root_rows)
    lines = [
        "# Christoffel Run-Extremal Adversarial Search",
        "",
        f"Words: [{output_prefix.name}_words.csv]({output_prefix.name}_words.csv)",
        f"Roots: [{output_prefix.name}_roots.csv]({output_prefix.name}_roots.csv)",
        f"Observed: [{output_prefix.name}_observed.csv]({output_prefix.name}_observed.csv)",
        f"Log: [{output_prefix.name}.log]({output_prefix.name}.log)",
        "",
        f"- words: `{len(word_rows)}`",
        f"- words with any endpoint root: `{success_words}/{len(word_rows)}`",
        f"- words with all endpoint roots: `{all_success_words}/{len(word_rows)}`",
        f"- successful roots: `{total_success_roots}/{len(root_rows)}`",
        f"- observed reflected roots successful: "
        f"`{sum(int(row['reflected_endpoint_success']) for row in observed_rows)}/{len(observed_rows)}`",
        "",
    ]
    failures = [row for row in word_rows if not int(row["any_success"])]
    if failures:
        lines.append("## No-success words")
        for row in failures[:24]:
            lines.append(
                f"- `({row['N_A']},{row['N_B']})`: "
                f"rho_run `{row['rho_run_NB_over_NA']}`, m `{row['m']}`, "
                f"worst `{row['worst_min_margin']}`"
            )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", default="")
    parser.add_argument("--observed-cases", default="")
    parser.add_argument("--observed-h-values", default="0")
    parser.add_argument("--max-total", type=int, default=120)
    parser.add_argument("--min-run-ratio", type=float, default=1.5)
    parser.add_argument("--max-run-ratio", type=float, default=RHO_STAR)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    pairs = list(generated_pairs(
        max_total=args.max_total,
        min_run_ratio=args.min_run_ratio,
        max_run_ratio=args.max_run_ratio,
    ))
    pairs.extend(parse_pairs(args.pairs))
    pairs = sorted(set(pairs), key=lambda pair: (pair[0] + pair[1], pair[0], pair[1]))
    word_rows: list[dict[str, object]] = []
    root_rows: list[dict[str, object]] = []
    for index, (n_a, n_b) in enumerate(pairs, start=1):
        print(f"building pair={n_a}:{n_b} index={index}/{len(pairs)}", flush=True)
        word_row, pair_root_rows = analyze_pair(n_a, n_b)
        word_rows.append(word_row)
        root_rows.extend(pair_root_rows)
        print(
            f"built pair={n_a}:{n_b} m={word_row['m']} "
            f"success={word_row['success_root_count']}/{word_row['root_count']} "
            f"best_margin={word_row['best_min_margin']} "
            f"worst_margin={word_row['worst_min_margin']}",
            flush=True,
        )

    observed_rows: list[dict[str, object]] = []
    observed_cases = tuple(parse_cases_spec(args.observed_cases)) if args.observed_cases else ()
    observed_h_values = parse_h_values(args.observed_h_values) or (0,)
    if observed_cases:
        observed_rows = build_observed_rows(cases=observed_cases, h_values=observed_h_values)

    output_words = args.output_prefix.parent / f"{args.output_prefix.name}_words.csv"
    output_roots = args.output_prefix.parent / f"{args.output_prefix.name}_roots.csv"
    output_observed = args.output_prefix.parent / f"{args.output_prefix.name}_observed.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(output_words, word_rows)
    append_csv_rows(output_roots, root_rows)
    append_csv_rows(output_observed, observed_rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(word_rows, root_rows, observed_rows, output_prefix=args.output_prefix))
    print(f"words_written={output_words}", flush=True)
    print(f"roots_written={output_roots}", flush=True)
    print(f"observed_written={output_observed}", flush=True)
    print(f"summary_written={output_md}", flush=True)


if __name__ == "__main__":
    main()
