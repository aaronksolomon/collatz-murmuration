"""Targeted ABC Layer 2 P4 selector-motion table."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values, parse_row_filter
from tools.probe_abc_layer2_p2_slack_difference import (
    build_slack_records,
    parse_cases_spec,
)

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/abc_layer2_p4_selector_motion_20260703"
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
        rows.append(
            {
                "n": record.case.n,
                "u": record.case.u,
                "parent_P": record.case.parent_p,
                "parent_J": record.case.parent_j,
                "Delta": "" if record.delta_param is None else record.delta_param,
                "delta": record.delta,
                "h": record.h,
                "alpha": record.alpha,
                "beta": record.beta,
                "W": record.width,
                "Pi": record.pi_p,
                "r_Q": record.r_q,
                "tau": record.tau,
                "G=tau-W": record.gap,
                "Delta_h_tau": "",
                "Delta_h_W": "",
                "Delta_h_G": "",
                "selector_hit": int(record.gap < 0),
                "residue_state": record.residue_state,
                "phase_p": record.phase_p,
                "entrance_b": record.entrance_b,
            }
        )

    by_row: dict[tuple[int, int, int, int], list[dict[str, object]]] = {}
    for row in rows:
        key = (int(row["n"]), int(row["u"]), int(row["parent_P"]), int(row["parent_J"]))
        by_row.setdefault(key, []).append(row)

    for items in by_row.values():
        items.sort(key=lambda row: int(row["h"]))
        previous: dict[str, object] | None = None
        for row in items:
            if previous is not None and int(row["h"]) == int(previous["h"]) + 1:
                row["Delta_h_tau"] = int(row["tau"]) - int(previous["tau"])
                row["Delta_h_W"] = int(row["W"]) - int(previous["W"])
                row["Delta_h_G"] = int(row["G=tau-W"]) - int(previous["G=tau-W"])
            previous = row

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

    print(f"selector_motion_written={output_path}")
    print(f"row_count={len(rows)}")
    print(f"case_count={len({(int(row['n']), int(row['u'])) for row in rows})}")


if __name__ == "__main__":
    main()
