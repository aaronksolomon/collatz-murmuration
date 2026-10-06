#!/usr/bin/env python3
"""Batch forcing-profile diagnostics for terminal-full monodromy records."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from datetime import date
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.report_monodromy_block_comparison import build_report  # noqa: E402

PANEL_FIELDS = [
    "case_id",
    "source",
    "ordinal",
    "u",
    "z",
    "N",
    "m",
    "tau",
    "q",
    "r",
    "g",
    "C_predecessor",
    "C_distinguished",
    "predecessor_ratio",
    "Theta_strong",
    "Theta_less_than_one",
    "C_difference_exact",
    "C_difference_float",
    "C_difference_positive",
    "term_delta_sign_word",
    "term_delta_single_crossing",
    "min_prefix_delta_float",
    "debt_exact",
    "recovery_exact",
    "recovery_ratio",
    "first_positive_prefix_index",
    "min_prefix_index",
    "min_prefix_exact",
    "min_tail_delta_float",
    "height_delta_word",
    "baseline_tail_exponent_delta_word",
    "baseline_tail_all_zero",
]


def _parse_word(text: str) -> tuple[int, ...]:
    value = json.loads(text)
    if not isinstance(value, list) or not all(isinstance(item, int) and item >= 0 for item in value):
        raise argparse.ArgumentTypeError("word must be a JSON list of nonnegative integers")
    return tuple(value)


def _word_from_row(row: dict[str, str]) -> tuple[int, ...] | None:
    raw = row.get("candidate_g") or row.get("g")
    if not raw or raw == "[]":
        return None
    value = json.loads(raw)
    if not isinstance(value, list) or not all(isinstance(item, int) and item >= 0 for item in value):
        return None
    return tuple(value)


def _iter_words(args: argparse.Namespace):
    ordinal = 0
    seen: set[tuple[int, ...]] = set()
    for word in args.include_word:
        ordinal += 1
        if args.unique and word in seen:
            continue
        seen.add(word)
        yield "include_word", ordinal, word
    for path in args.input_csv:
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                word = _word_from_row(row)
                if word is None:
                    continue
                ordinal += 1
                if args.unique and word in seen:
                    continue
                seen.add(word)
                yield f"input_csv:{path.name}", ordinal, word


def _panel_row(case_id: int, source: str, ordinal: int, summary: dict[str, object]) -> dict[str, object]:
    baseline_tail = json.loads(str(summary["baseline_tail_exponent_delta_word"]))
    return {
        "case_id": case_id,
        "source": source,
        "ordinal": ordinal,
        "u": summary["u"],
        "z": summary["z"],
        "N": summary["N"],
        "m": summary["m"],
        "tau": summary["tau"],
        "q": summary["q"],
        "r": summary["r"],
        "g": summary["g"],
        "C_predecessor": summary["C_predecessor"],
        "C_distinguished": summary["C_distinguished"],
        "predecessor_ratio": summary["predecessor_ratio"],
        "Theta_strong": summary["Theta_strong"],
        "Theta_less_than_one": summary["Theta_less_than_one"],
        "C_difference_exact": summary["C_difference_exact"],
        "C_difference_float": summary["C_difference_float"],
        "C_difference_positive": summary["C_difference_positive"],
        "term_delta_sign_word": summary["term_delta_sign_word"],
        "term_delta_single_crossing": summary["term_delta_single_crossing"],
        "min_prefix_delta_float": summary["min_prefix_delta_float"],
        "debt_exact": summary["debt_exact"],
        "recovery_exact": summary["recovery_exact"],
        "recovery_ratio": summary["recovery_ratio"],
        "first_positive_prefix_index": summary["first_positive_prefix_index"],
        "min_prefix_index": summary["min_prefix_index"],
        "min_prefix_exact": summary["min_prefix_exact"],
        "min_tail_delta_float": summary["min_tail_delta_float"],
        "height_delta_word": summary["height_delta_word"],
        "baseline_tail_exponent_delta_word": summary["baseline_tail_exponent_delta_word"],
        "baseline_tail_all_zero": all(value == "0" for value in baseline_tail),
    }


def _write_summary(
    *,
    output_md: Path,
    output_csv: Path,
    args: argparse.Namespace,
    elapsed: float,
    scanned: int,
    accepted: int,
    skipped: Counter[str],
    rows: list[dict[str, object]],
) -> None:
    n_counts = Counter(str(row["N"]) for row in rows)
    beyond_n4 = [row for row in rows if int(row["N"]) > 4]
    positive = sum(str(row["C_difference_positive"]) == "True" for row in rows)
    theta_lt_one = sum(str(row["Theta_less_than_one"]) == "True" for row in rows)
    baseline_tail_zero = sum(str(row["baseline_tail_all_zero"]) == "True" for row in rows)
    lines = [
        "# Monodromy Profile Panel",
        "",
        f"Generated: {date.today()}",
        "",
        f"- output CSV: `{output_csv}`",
        f"- scanned candidate words: `{scanned}`",
        f"- accepted terminal-full comparison rows: `{accepted}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        "",
        "## Counts",
        "",
        "```text",
        f"N counts: {dict(sorted(n_counts.items()))}",
        f"N>4 accepted: {len(beyond_n4)}",
        f"C_predecessor > C_distinguished: {positive}/{accepted}",
        f"Theta < 1: {theta_lt_one}/{accepted}",
        f"baseline-tail delta all zero: {baseline_tail_zero}/{accepted}",
        f"skipped: {dict(sorted(skipped.items()))}",
        "```",
        "",
        "## Accepted Rows",
        "",
        "| case | source | u | z | N | ratio | Theta | sign word | min prefix | baseline-tail zero | g |",
        "|---:|---|---:|---:|---:|---:|---:|---|---:|---|---|",
    ]
    for row in rows[: args.report_top]:
        lines.append(
            f"| {row['case_id']} | `{row['source']}` | {row['u']} | {row['z']} | {row['N']} | "
            f"{row['predecessor_ratio']} | {row['Theta_strong']} | `{row['term_delta_sign_word']}` | "
            f"{row['min_prefix_delta_float']} | {row['baseline_tail_all_zero']} | `{row['g']}` |"
        )
    output_md.write_text("\n".join(lines) + "\n")


def run(args: argparse.Namespace) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    last = start
    scanned = 0
    accepted = 0
    skipped: Counter[str] = Counter()
    rows: list[dict[str, object]] = []
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=PANEL_FIELDS)
        writer.writeheader()
        handle.flush()
        for source, ordinal, word in _iter_words(args):
            scanned += 1
            try:
                summary, _comparison, _predecessor, _distinguished = build_report(
                    word=word,
                    baseline_mode=args.baseline_mode,
                )
            except ValueError as exc:
                skipped[str(exc)] += 1
                continue
            row = _panel_row(accepted + 1, source, ordinal, summary)
            accepted += 1
            rows.append(row)
            writer.writerow(row)
            handle.flush()
            now = time.monotonic()
            if accepted % args.progress_interval == 0 or now - last >= args.heartbeat_seconds:
                n_counts = Counter(str(item["N"]) for item in rows)
                print(
                    f"PROGRESS scanned={scanned} accepted={accepted} "
                    f"N_counts={dict(sorted(n_counts.items()))} elapsed={now - start:.2f}s",
                    flush=True,
                )
                last = now
    elapsed = time.monotonic() - start
    _write_summary(
        output_md=args.output_md,
        output_csv=args.output_csv,
        args=args,
        elapsed=elapsed,
        scanned=scanned,
        accepted=accepted,
        skipped=skipped,
        rows=rows,
    )
    print("=" * 72, flush=True)
    print(f"Scanned words: {scanned}", flush=True)
    print(f"Accepted rows: {accepted}", flush=True)
    print(f"Wrote CSV: {args.output_csv}", flush=True)
    print(f"Wrote markdown: {args.output_md}", flush=True)


def _parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-word", type=_parse_word, action="append", default=[])
    parser.add_argument("--input-csv", type=Path, action="append", default=[])
    parser.add_argument("--baseline-mode", choices=["column-floor", "canonical"], default="column-floor")
    parser.add_argument("--unique", action="store_true")
    parser.add_argument("--report-top", type=int, default=40)
    parser.add_argument("--progress-interval", type=int, default=1)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/monodromy_profile_panel_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/monodromy_profile_panel_{today}.md"),
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    print("Monodromy profile panel", flush=True)
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    run(args)


if __name__ == "__main__":
    main()
