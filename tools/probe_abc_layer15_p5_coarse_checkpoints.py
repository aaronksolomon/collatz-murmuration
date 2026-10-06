"""Coarse higher-row P5 continuation using symbolic/checkpoint data only."""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_ab_sturmian_layer import transport_data_to_entrance
from tools.probe_abc_layer15_p5_normalized_interface import (
    TARGET_CYLINDER,
    branch_label,
    local_word_for_support_index,
    parse_cases_spec,
    parse_h_values,
)

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer15_p5/abc_layer15_p5_coarse_checkpoints_20260702"
DEFAULT_CASES = (
    "14177:8943:84:53,"
    "28373:17898:84:53,"
    "22619:14270:1054:665,"
    "45807:28899:1054:665,"
    "90075:56827:1054:665"
)
DEFAULT_H_VALUES = "0,1,2,4,6,10,11"


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    with path.open("a", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        if not exists or path.stat().st_size == 0:
            writer.writeheader()
        writer.writerows(rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--h-values", default=DEFAULT_H_VALUES)
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    cases = parse_cases_spec(args.cases)
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        raise ValueError("coarse checkpoints require explicit --h-values")

    checkpoints_path = args.output_prefix.parent / f"{args.output_prefix.name}_checkpoints.csv"
    summary_path = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    for path in (checkpoints_path, summary_path):
        if path.exists():
            path.unlink()

    started = time.monotonic()
    row_summaries: list[dict[str, object]] = []

    for index, case in enumerate(cases, start=1):
        support_index = case.parent_j + 1
        support_point = (support_index * case.n) // case.u
        phase = support_point + 1
        defect = case.parent_j * case.n - case.parent_p * case.u
        margin = 8 * case.u - 5 * case.n
        row_branch = branch_label(defect=defect, margin=margin, parent_j=case.parent_j, u=case.u)
        local_word = local_word_for_support_index(case.n, case.u, support_index=support_index)
        word = uniform_ab_parity_vector(case.n, case.u)

        checkpoint_rows: list[dict[str, object]] = []
        odd_values: list[int] = []
        b_values: list[int] = []
        for h in h_values:
            entrance = (phase + h) % case.n
            ell, odd, offset = transport_data_to_entrance(word, start=phase, entrance=entrance)
            b_p = 3**odd
            row = {
                "n": case.n,
                "u": case.u,
                "parent_P": case.parent_p,
                "parent_J": case.parent_j,
                "determinant_defect": defect,
                "margin_M": margin,
                "branch_label": row_branch,
                "support_phase": phase,
                "support_index_J_plus_1": support_index,
                "local_word": local_word,
                "target_cylinder_flag": int(local_word == TARGET_CYLINDER),
                "h": h,
                "entrance": entrance,
                "ell": ell,
                "odd": odd,
                "offset": offset,
                "B_p": b_p,
            }
            checkpoint_rows.append(row)
            odd_values.append(odd)
            b_values.append(b_p)

        append_csv_rows(checkpoints_path, checkpoint_rows)
        row_summary = {
            "n": case.n,
            "u": case.u,
            "parent_P": case.parent_p,
            "parent_J": case.parent_j,
            "determinant_defect": defect,
            "margin_M": margin,
            "branch_label": row_branch,
            "support_phase": phase,
            "local_word": local_word,
            "target_cylinder_flag": int(local_word == TARGET_CYLINDER),
            "h_values": jsonish(list(h_values)),
            "odd_values": jsonish(odd_values),
            "B_p_values": jsonish(b_values),
        }
        row_summaries.append(row_summary)
        append_csv_rows(summary_path, [row_summary])

        elapsed = max(time.monotonic() - started, 1e-9)
        print(
            f"[abc-p5-coarse-row] n={case.n} u={case.u} P/J={case.parent_p}/{case.parent_j} "
            f"delta={defect} branch={row_branch} word={local_word} rate={index / elapsed:.2f}_rows_per_s",
            file=sys.stderr,
            flush=True,
        )

    print(f"checkpoints_written={checkpoints_path}")
    print(f"row_summary_written={summary_path}")
    print(f"checkpoint_rows={sum(len(h_values) for _ in cases)}")
    print(f"row_summary_rows={len(row_summaries)}")


if __name__ == "__main__":
    main()
