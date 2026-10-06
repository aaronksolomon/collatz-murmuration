"""Focused P5 normalized carry-interface probe for ABC Layer 1.5."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_ab_sturmian_layer import (
    DEFAULT_CENTERED_GATE,
    DEFAULT_FLOOR_GATE,
    harmful_middle_shape,
    selector_metrics,
)
from tools.probe_abc_layer1_d3_cylinder import TARGET_CYLINDER
from tools.probe_abc_layer1_falsification import active_cell_intervals_for_candidates

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer15_p5/abc_layer15_p5_normalized_interface_20260702"
DEFAULT_CASES = (
    "149:94:84:53,"
    "485:306:84:53,"
    "1997:1259:84:53,"
    "3929:2477:84:53,"
    "7205:4545:84:53,"
    "1539:971:1054:665,"
    "4701:2966:1054:665"
)
DEFAULT_H_VALUES = ""


@dataclass(frozen=True)
class CaseSpec:
    n: int
    u: int
    parent_p: int
    parent_j: int


@dataclass(frozen=True)
class LightBundle:
    word: tuple[int, ...]
    ab_values: tuple[object, ...]
    ab_floor: object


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


def parse_cases_spec(spec: str) -> tuple[CaseSpec, ...]:
    cases: list[CaseSpec] = []
    for chunk in spec.split(","):
        item = chunk.strip()
        if not item:
            continue
        n_text, u_text, p_text, j_text = item.split(":")
        cases.append(
            CaseSpec(
                n=int(n_text),
                u=int(u_text),
                parent_p=int(p_text),
                parent_j=int(j_text),
            )
        )
    if not cases:
        raise ValueError("expected at least one case")
    return tuple(cases)


def parse_h_values(spec: str) -> tuple[int, ...] | None:
    item = spec.strip()
    if not item:
        return None
    values: list[int] = []
    for chunk in item.split(","):
        entry = chunk.strip()
        if not entry:
            continue
        values.append(int(entry))
    if not values:
        return None
    return tuple(dict.fromkeys(values))


def local_word_for_support_index(n: int, u: int, *, support_index: int, radius: int = 3) -> str:
    start = max(0, support_index - radius)
    stop = min(u, support_index + radius + 1)
    gaps = [((j + 1) * n) // u - (j * n) // u for j in range(start, stop)]
    return "-".join(str(value) for value in gaps)


def branch_label(*, defect: int, margin: int, parent_j: int, u: int) -> str:
    if not (0 <= defect < margin):
        return "outside-cylinder"
    if defect * parent_j < u:
        return "cf-small"
    return "wide-window"


def build_light_bundle(n: int, u: int) -> LightBundle:
    word = uniform_ab_parity_vector(n, u)
    profile = cyclic_cocycle_profile(word)
    return LightBundle(
        word=word,
        ab_values=profile.fixed_points,
        ab_floor=profile.floor_coordinate,
    )


def run_probe(
    *,
    cases: tuple[CaseSpec, ...],
    max_h: int,
    h_values: tuple[int, ...] | None,
    output_prefix: Path,
) -> tuple[list[dict[str, object]], list[dict[str, object]], list[dict[str, object]]]:
    bundle_map = {(case.n, case.u): build_light_bundle(case.n, case.u) for case in cases}

    detail_path = output_prefix.parent / f"{output_prefix.name}_ledger.csv"
    row_summary_path = output_prefix.parent / f"{output_prefix.name}_rows.csv"
    h_summary_path = output_prefix.parent / f"{output_prefix.name}_h_summary.csv"
    for path in (detail_path, row_summary_path, h_summary_path):
        if path.exists():
            path.unlink()

    started = time.monotonic()
    detail_rows: list[dict[str, object]] = []
    row_summary_rows: list[dict[str, object]] = []
    h_summary_input: list[dict[str, object]] = []

    for index, case in enumerate(cases, start=1):
        bundle = bundle_map[(case.n, case.u)]
        support_index = case.parent_j + 1
        support_point = (support_index * case.n) // case.u
        phase = support_point + 1
        defect = case.parent_j * case.n - case.parent_p * case.u
        margin = 8 * case.u - 5 * case.n
        local_word = local_word_for_support_index(case.n, case.u, support_index=support_index)
        row_branch = branch_label(defect=defect, margin=margin, parent_j=case.parent_j, u=case.u)

        row_detail: list[dict[str, object]] = []
        negative_h_values: list[int] = []
        b_sequence: list[int] = []
        r_sequence: list[int] = []
        tau_sequence: list[int] = []
        w_sequence: list[int] = []
        gap_sequence: list[int] = []
        corridor_sequence: list[str] = []

        epsilon_gate = DEFAULT_CENTERED_GATE / case.n
        h_iterable = h_values if h_values is not None else tuple(range(0, max_h + 1))
        for h in h_iterable:
            if h < 0:
                raise ValueError("h values must be nonnegative")
            entrance = (phase + h) % case.n
            intervals = active_cell_intervals_for_candidates(
                bundle.word,
                entrance=entrance,
                ab_values=bundle.ab_values,
                ab_floor=bundle.ab_floor,
                floor_gate=DEFAULT_FLOOR_GATE,
                epsilon=epsilon_gate,
                candidates=(phase,),
            )
            if not intervals:
                continue
            interval = intervals[0]
            audit = harmful_middle_shape(
                interval_first=int(interval["first"]),
                interval_last=int(interval["last"]),
                ell=int(interval["ell"]),
                odd=int(interval["odd"]),
                offset=int(interval["offset"]),
            )
            selector = selector_metrics(
                interval_first=int(interval["first"]),
                interval_last=int(interval["last"]),
                q_residue=audit["q_residue"],
                q_modulus=audit["q_modulus"],
            )
            corridor = (
                "singleton-residue"
                if int(audit["q_count"]) <= 1
                else ("dyadic-trivial" if int(interval["odd"]) == 0 else "sparse-residue-corridor")
            )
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
                "entrance": entrance,
                "h": h,
                "B_p": int(interval["pow3_odd"]),
                "r_Q": int(audit["q_residue"]),
                "tau_p": int(selector["tau_p"]),
                "W_p": int(selector["W_p"]),
                "selector_gap": int(selector["selector_gap"]),
                "expected_corridor_type": corridor,
            }
            row_detail.append(row)
            detail_rows.append(row)
            if int(selector["selector_gap"]) < 0:
                negative_h_values.append(h)
                b_sequence.append(int(interval["pow3_odd"]))
                r_sequence.append(int(audit["q_residue"]))
                tau_sequence.append(int(selector["tau_p"]))
                w_sequence.append(int(selector["W_p"]))
                gap_sequence.append(int(selector["selector_gap"]))
                corridor_sequence.append(corridor)
                h_summary_input.append(row)

        append_csv_rows(detail_path, row_detail)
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
            "negative_h_count": len(negative_h_values),
            "negative_h_start": "" if not negative_h_values else negative_h_values[0],
            "negative_h_end": "" if not negative_h_values else negative_h_values[-1],
            "negative_h_values": jsonish(negative_h_values),
            "negative_B_p_sequence": jsonish(b_sequence),
            "negative_r_Q_sequence": jsonish(r_sequence),
            "negative_tau_sequence": jsonish(tau_sequence),
            "negative_W_p_sequence": jsonish(w_sequence),
            "negative_selector_gap_sequence": jsonish(gap_sequence),
            "negative_corridor_sequence": jsonish(corridor_sequence),
        }
        row_summary_rows.append(row_summary)
        append_csv_rows(row_summary_path, [row_summary])

        elapsed = max(time.monotonic() - started, 1e-9)
        h_range = "-" if not negative_h_values else f"{negative_h_values[0]}..{negative_h_values[-1]}"
        print(
            f"[abc-p5-row] n={case.n} u={case.u} P/J={case.parent_p}/{case.parent_j} "
            f"delta={defect} branch={row_branch} h={h_range} neg={len(negative_h_values)} "
            f"rate={index / elapsed:.2f}_rows_per_s",
            file=sys.stderr,
            flush=True,
        )

    h_groups: dict[tuple[int, int, int], list[dict[str, object]]] = {}
    for row in h_summary_input:
        key = (int(row["parent_P"]), int(row["parent_J"]), int(row["h"]))
        h_groups.setdefault(key, []).append(row)

    h_summary_rows: list[dict[str, object]] = []
    for key in sorted(h_groups):
        items = h_groups[key]
        h_summary_rows.append(
            {
                "parent_P": key[0],
                "parent_J": key[1],
                "h": key[2],
                "row_count": len(items),
                "defect_values": jsonish(sorted({int(item["determinant_defect"]) for item in items})),
                "branch_labels": jsonish(sorted({str(item["branch_label"]) for item in items})),
                "B_p_values": jsonish(sorted({int(item["B_p"]) for item in items})),
                "r_Q_values": jsonish(sorted({int(item["r_Q"]) for item in items})),
                "corridor_values": jsonish(sorted({str(item["expected_corridor_type"]) for item in items})),
                "selector_gap_min": min(int(item["selector_gap"]) for item in items),
                "selector_gap_max": max(int(item["selector_gap"]) for item in items),
                "tau_p_min": min(int(item["tau_p"]) for item in items),
                "tau_p_max": max(int(item["tau_p"]) for item in items),
                "W_p_min": min(int(item["W_p"]) for item in items),
                "W_p_max": max(int(item["W_p"]) for item in items),
            }
        )
    append_csv_rows(h_summary_path, h_summary_rows)
    return detail_rows, row_summary_rows, h_summary_rows


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--max-h", type=int, default=11)
    parser.add_argument("--h-values", default=DEFAULT_H_VALUES)
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    detail_rows, row_summary_rows, h_summary_rows = run_probe(
        cases=parse_cases_spec(args.cases),
        max_h=args.max_h,
        h_values=parse_h_values(args.h_values),
        output_prefix=args.output_prefix,
    )
    print(f"ledger_written={args.output_prefix.parent / f'{args.output_prefix.name}_ledger.csv'}")
    print(f"row_summary_written={args.output_prefix.parent / f'{args.output_prefix.name}_rows.csv'}")
    print(f"h_summary_written={args.output_prefix.parent / f'{args.output_prefix.name}_h_summary.csv'}")
    print(f"ledger_rows={len(detail_rows)}")
    print(f"row_summary_rows={len(row_summary_rows)}")
    print(f"h_summary_rows={len(h_summary_rows)}")


if __name__ == "__main__":
    main()
