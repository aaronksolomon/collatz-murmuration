#!/usr/bin/env python3
"""Summarize one or more streamed SZA CRT/amplitude bridge tables."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path


def summarize(  # noqa: C901
    paths: list[Path],
) -> dict[tuple[int, int], dict[str, object]]:
    """Aggregate gate outcomes by row without materializing bridge records."""
    summaries: dict[tuple[int, int], dict[str, object]] = {}
    for path in paths:
        with path.open(newline="", encoding="utf-8") as handle:
            for record in csv.DictReader(handle):
                key = (int(record["n"]), int(record["u"]))
                if key not in summaries:
                    summaries[key] = {
                        "positive": 0,
                        "survivors": 0,
                        "terminal": 0,
                        "rank_total": Counter(),
                        "rank_survivors": Counter(),
                        "height_survivors": Counter(),
                        "lift_histogram": Counter(),
                        "proper_a1_pass": 0,
                        "proper_total": 0,
                        "low_rank_failures": Counter(),
                    }
                summary = summaries[key]
                rank = int(record["top_rank"])
                survivor = bool(int(record["gate_survivor"]))
                summary["positive"] = int(summary["positive"]) + 1
                summary["survivors"] = int(summary["survivors"]) + int(survivor)
                summary["terminal"] = int(summary["terminal"]) + int(record["terminal_hit"])
                rank_total = summary["rank_total"]
                rank_survivors = summary["rank_survivors"]
                if not isinstance(rank_total, Counter) or not isinstance(rank_survivors, Counter):
                    raise TypeError("rank counters lost their type")
                rank_total[rank] += 1
                if survivor:
                    rank_survivors[rank] += 1
                    height_survivors = summary["height_survivors"]
                    lift_histogram = summary["lift_histogram"]
                    if not isinstance(height_survivors, Counter) or not isinstance(lift_histogram, Counter):
                        raise TypeError("survivor counters lost their type")
                    height_survivors[int(record["height"])] += 1
                    lift_histogram[int(record["crt_a2_candidate_count"])] += 1
                if rank >= 3:
                    summary["proper_total"] = int(summary["proper_total"]) + 1
                    summary["proper_a1_pass"] = int(summary["proper_a1_pass"]) + int(
                        int(record["crt_a1_candidate_count"]) > 0
                    )
                else:
                    failures = summary["low_rank_failures"]
                    if not isinstance(failures, Counter):
                        raise TypeError("low-rank counter lost its type")
                    amplitudes = tuple(Fraction(value) for value in json.loads(record["low_rank_amplitudes"]))
                    if any(value.denominator != 1 for value in amplitudes):
                        failures["nonintegral"] += 1
                    elif any(value.numerator % 2 == 0 for value in amplitudes):
                        failures["integral_even"] += 1
                    elif any(value.numerator < 1 or value.numerator > int(record["cap_floor"]) for value in amplitudes):
                        failures["integral_outside_cap"] += 1
                    else:
                        failures["integral_cap_pass"] += 1
    return summaries


def _counter_text(counter: Counter[int] | Counter[str]) -> str:
    return ", ".join(f"{key}: {value}" for key, value in sorted(counter.items())) or "none"


def write_summary(
    output: Path,
    summaries: dict[tuple[int, int], dict[str, object]],
    inputs: list[Path],
) -> None:
    """Write the factual multi-run probe summary."""
    if output.exists():
        raise FileExistsError(f"refusing to overwrite existing summary: {output}")
    total_positive = sum(int(summary["positive"]) for summary in summaries.values())
    total_survivors = sum(int(summary["survivors"]) for summary in summaries.values())
    total_terminal = sum(int(summary["terminal"]) for summary in summaries.values())
    rank_total: Counter[int] = Counter()
    rank_survivors: Counter[int] = Counter()
    lift_histogram: Counter[int] = Counter()
    low_failures: Counter[str] = Counter()
    for summary in summaries.values():
        rank_total.update(summary["rank_total"])
        rank_survivors.update(summary["rank_survivors"])
        lift_histogram.update(summary["lift_histogram"])
        low_failures.update(summary["low_rank_failures"])

    lines = [
        "# SZA First-Return CRT/Amplitude Gate — Multi-Run Summary",
        "",
        "Date: 2026-08-08",
        "",
        "Status: completed finite probe outcome; supporting evidence only",
        "",
        "## Scope",
        "",
        "The calibration and held-out runs exhaust the six preregistered",
        "coprime positive rows. The gate uses only the peeled source and the",
        "certified SZA-R6 amplitude cap; terminal residuals are post-gate",
        "calibration columns.",
        "",
        "Raw bridge tables:",
        "",
        *[f"- [`{path.name}`](./{path.name})" for path in inputs],
        "",
        "## Row Outcomes",
        "",
        "| Row | Positive bridges | Proper-rank bridges | CRT-A1 pass | "
        "CRT-A2 survivors | Survivor rate | Terminal hits |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for (n, u), summary in sorted(summaries.items()):
        proper = int(summary["proper_total"])
        survivors = int(summary["survivors"])
        lines.append(
            f"| $({n},{u})$ | {summary['positive']:,} | {proper:,} | "
            f"{int(summary['proper_a1_pass']):,} | {survivors:,} | "
            f"{survivors / int(summary['positive']):.4%} overall; "
            f"{survivors / proper if proper else 0:.4%} proper-rank | {summary['terminal']:,} |"
        )
    lines.extend(
        [
            "",
            f"Across all rows, {total_survivors:,} of {total_positive:,} positive bridges",
            f"survive CRT-A2; {total_terminal:,} terminal hits occur.",
            "",
            "## Rank And Lift Decomposition",
            "",
            f"- all positive bridges by top rank: `{_counter_text(rank_total)}`",
            f"- CRT-A2 survivors by top rank: `{_counter_text(rank_survivors)}`",
            f"- survivor lift-count histogram: `{_counter_text(lift_histogram)}`",
            f"- low-rank exact-circuit dispositions: `{_counter_text(low_failures)}`",
            "",
            "Every rank-one and rank-two bridge fails because its exact",
            "contracted amplitude is nonintegral; none reaches the oddness or",
            "cap tests. All survivors therefore have at least three top",
            "components.",
            "",
            "## Probe Outcome",
            "",
            "The source-side gate is strongly excluding on the full legal",
            "population, principally because the exact low-rank circuits are",
            "nonintegral. On the proper-rank population its strength is",
            "partial and weakens on the held-out row. Multiple lifts remain",
            "common, so radius-one amplitude information has not produced a",
            "uniform local exclusion.",
            "",
            "The next computation should split by top rank. Rank three has no",
            "larger proper two-sided first-return window and should be treated",
            "as an exact triangle language. Ranks at least four admit proper",
            "wider asymmetric windows and can be tested by an adaptive-radius",
            "CRT/amplitude extension. This is a probe boundary, not a research",
            "direction or an exclusion claim.",
            "",
            "## Reproduction",
            "",
            "The run commands, detached session names, cap certificates, logs,",
            "checkpoints, row tables, and generic per-run summaries share each",
            "input table's filename prefix in this directory.",
        ]
    )
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    summaries = summarize(args.inputs)
    write_summary(args.output, summaries, args.inputs)
    print(f"[complete] wrote {args.output}", flush=True)


if __name__ == "__main__":
    main()
