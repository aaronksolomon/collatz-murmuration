"""Targeted ABC Layer 2 P5 support-adjacency classifier."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import bisect
import csv
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer15_p5_normalized_interface import local_word_for_support_index
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values, parse_row_filter
from tools.probe_abc_layer2_p2_slack_difference import (
    build_slack_records,
    build_row_static,
    parse_cases_spec,
)

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/abc_layer2_p5_support_adjacency_20260703"
DEFAULT_CASES = (
    "149:94:84:53,"
    "485:306:84:53,"
    "1539:971:1054:665,"
    "4701:2966:1054:665,"
    "1997:1259:84:53,"
    "3929:2477:84:53,"
    "7205:4545:84:53"
)


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def nearest_support_index(support_positions: tuple[int, ...], *, target_q: int) -> int:
    if not support_positions:
        raise ValueError("support_positions must be nonempty")
    insertion = bisect.bisect_left(support_positions, target_q)
    candidates: list[tuple[int, int, int]] = []
    for index in (insertion - 1, insertion):
        if 0 <= index < len(support_positions):
            q_value = support_positions[index]
            candidates.append((abs(target_q - q_value), abs(index), index))
    if not candidates:
        raise ValueError("no support candidate available")
    candidates.sort()
    return candidates[0][2]


def classify_wall_context(*, n: int, u: int, support_index: int, support_q: int) -> tuple[int, str, str]:
    margin_m = 8 * u - 5 * n
    wall_delta = support_index * n - support_q * u - (n - u)
    wall_class = "outside"
    if 3 * u - 2 * n <= wall_delta < 0:
        wall_class = "left-neighbor"
    elif 0 <= wall_delta < margin_m:
        wall_class = "active-main"
    elif margin_m <= wall_delta < 5 * u - 3 * n:
        wall_class = "right-neighbor"
    local_word = local_word_for_support_index(n, u, support_index=support_index)
    return wall_delta, wall_class, local_word


def selector_hit_or_gap_text(gap: int) -> str:
    if gap < 0:
        return "hit"
    return f"gap:{gap}"


def build_rows(
    *,
    cases_spec: str,
    h_values: tuple[int, ...],
    include_rows: set[tuple[int, int]] | None,
) -> list[dict[str, object]]:
    records = build_slack_records(
        cases_spec=cases_spec,
        h_values=h_values,
        include_rows=include_rows,
    )
    rows: list[dict[str, object]] = []
    for record in records:
        row_static = build_row_static(record.case.n, record.case.u)
        support_positions = row_static.support_positions
        phase_p = record.phase_p
        target_q = phase_p - 1
        support_index = nearest_support_index(support_positions, target_q=target_q)
        support_q = support_positions[support_index]
        wall_delta, wall_class, local_word = classify_wall_context(
            n=record.case.n,
            u=record.case.u,
            support_index=support_index,
            support_q=support_q,
        )
        rows.append(
            {
                "n": record.case.n,
                "u": record.case.u,
                "parent_P": record.case.parent_p,
                "parent_J": record.case.parent_j,
                "Delta": "" if record.delta_param is None else record.delta_param,
                "delta": record.delta,
                "p": phase_p,
                "h": record.h,
                "nearest_support_q": support_q,
                "nearest_support_j": support_index,
                "p_minus_1_minus_qj": target_q - support_q,
                "wall_delta": wall_delta,
                "wall_class": wall_class,
                "local_word": local_word,
                "endpoint_winners": record.endpoint_winners,
                "selector_hit_or_gap": selector_hit_or_gap_text(record.gap),
            }
        )
    rows.sort(key=lambda row: (int(row["parent_P"]), int(row["parent_J"]), int(row["delta"]), int(row["h"])))
    return rows


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--max-h", type=int, default=12)
    parser.add_argument("--h-values", default="")
    parser.add_argument("--include-rows", default="")
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    parse_cases_spec(args.cases)
    include_rows = parse_row_filter(args.include_rows)
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(0, args.max_h + 1))

    rows = build_rows(
        cases_spec=args.cases,
        h_values=h_values,
        include_rows=include_rows,
    )
    output_path = args.output_prefix.parent / f"{args.output_prefix.name}.csv"
    append_csv_rows(output_path, rows)

    print(f"support_adjacency_written={output_path}")
    print(f"row_count={len(rows)}")
    print(f"case_count={len({(int(row['n']), int(row['u'])) for row in rows})}")


if __name__ == "__main__":
    main()
