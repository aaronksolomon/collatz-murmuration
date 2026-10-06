"""Compact relationship probe for section 20 two-arc frontier data."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values, parse_row_filter
from tools.probe_abc_layer2_two_arc_green_frontier import (
    build_row_static,
    fraction_text,
    in_forward_open_closed,
    jsonish,
    shifted_word,
    transport_to_target,
)
from tools.probe_abc_layer2_two_arc_green_frontier import (
    build_rows as build_frontier_rows,
)

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/two_arc_green_relationships_20260703"
DEFAULT_CASES = "1997:1259:84:53,3929:2477:84:53,7205:4545:84:53"


def parse_cases_spec(spec: str) -> tuple[tuple[int, int, int, int], ...]:
    cases: list[tuple[int, int, int, int]] = []
    for chunk in spec.split(","):
        item = chunk.strip()
        if not item:
            continue
        n_text, u_text, p_text, q_text = item.split(":")
        cases.append((int(n_text), int(u_text), int(p_text), int(q_text)))
    if not cases:
        raise ValueError("expected at least one case")
    return tuple(cases)


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def detect_dipoles(
    flip_positions: list[int],
    flip_signs: dict[int, int],
) -> tuple[list[tuple[int, int]], list[int]]:
    dipoles: list[tuple[int, int]] = []
    used: set[int] = set()
    ordered = sorted(flip_positions)
    for left, right in zip(ordered, ordered[1:]):
        if right != left + 1:
            continue
        if left in used or right in used:
            continue
        if flip_signs[left] == -1 and flip_signs[right] == 1:
            dipoles.append((left, right))
            used.add(left)
            used.add(right)
    singles = [phase for phase in ordered if phase not in used]
    return dipoles, singles


def build_rows(
    *,
    cases_spec: str,
    h_values: tuple[int, ...],
    include_rows: set[tuple[int, int]] | None,
) -> list[dict[str, object]]:
    frontier_rows, _arc_rows = build_frontier_rows(
        cases_spec=cases_spec,
        h_values=h_values,
        include_rows=include_rows,
        progress_every=0,
    )
    frontier_index = {
        (int(row["n"]), int(row["u"]), int(row["h"])): row
        for row in frontier_rows
    }

    rows: list[dict[str, object]] = []
    for n, u_defect, parent_p, parent_q in parse_cases_spec(cases_spec):
        if include_rows is not None and (n, u_defect) not in include_rows:
            continue
        for h in h_values:
            frontier = frontier_index[(n, u_defect, h)]
            u_baseline = int(frontier["baseline_u"])
            p = int(frontier["p"])
            r0 = int(frontier["r0"])
            b = int(frontier["b"])

            baseline_word = shifted_word(build_row_static(n, u_baseline).word, shift=b)
            defect_word = shifted_word(build_row_static(n, u_defect).word, shift=b)

            flip_positions = [idx for idx, (a, d) in enumerate(zip(baseline_word, defect_word, strict=False)) if a != d]
            flip_signs = {idx: defect_word[idx] - baseline_word[idx] for idx in flip_positions}
            dipoles, singles = detect_dipoles(flip_positions, flip_signs)

            arc_r0_to_2_flips = [
                idx for idx in flip_positions
                if in_forward_open_closed(start=r0, stop=2, phase=(idx + 1) % n, n=n)
            ]
            arc_2_to_r0_flips = [idx for idx in flip_positions if idx not in arc_r0_to_2_flips]

            dipoles_arc_r0_to_2 = [
                pair for pair in dipoles
                if pair[0] in arc_r0_to_2_flips and pair[1] in arc_r0_to_2_flips
            ]
            dipoles_arc_2_to_r0 = [
                pair for pair in dipoles
                if pair[0] in arc_2_to_r0_flips and pair[1] in arc_2_to_r0_flips
            ]

            pos_count = sum(1 for idx in flip_positions if flip_signs[idx] > 0)
            neg_count = sum(1 for idx in flip_positions if flip_signs[idx] < 0)

            coeff_0, offset_0 = transport_to_target(baseline_word, source_phase=2, target_phase=p)
            coeff_d, offset_d = transport_to_target(defect_word, source_phase=2, target_phase=p)
            c_star_0 = offset_0 * (2**parent_p)
            c_star_d = offset_d * (2**parent_p)
            c_star_diff = c_star_d - c_star_0

            sum_pos = Fraction(frontier["sum_KF_arc_r0_to_2"])
            sum_neg = Fraction(frontier["sum_KF_arc_2_to_r0"])
            dominance_ratio = abs(float(sum_neg)) / abs(float(sum_pos)) if sum_pos != 0 else float("inf")

            rows.append(
                {
                    "n": n,
                    "u": u_defect,
                    "baseline_u": u_baseline,
                    "parent_P": parent_p,
                    "parent_Q": parent_q,
                    "h": h,
                    "p": p,
                    "r0": r0,
                    "Pi_star_match_flag": int(coeff_0 == coeff_d),
                    "C_star_diff": fraction_text(c_star_diff),
                    "C_star_diff_sign": -1 if c_star_diff < 0 else 1 if c_star_diff > 0 else 0,
                    "flip_count_total": len(flip_positions),
                    "flip_pos_count_total": pos_count,
                    "flip_neg_count_total": neg_count,
                    "dipole_count": len(dipoles),
                    "dipole_flip_coverage": fraction_text(Fraction(2 * len(dipoles), max(1, len(flip_positions)))),
                    "unpaired_flip_count": len(singles),
                    "arc_r0_to_2_flip_count": len(arc_r0_to_2_flips),
                    "arc_2_to_r0_flip_count": len(arc_2_to_r0_flips),
                    "arc_r0_to_2_dipole_count": len(dipoles_arc_r0_to_2),
                    "arc_2_to_r0_dipole_count": len(dipoles_arc_2_to_r0),
                    "arc_signs": f"{frontier['arc_r0_to_2_sign']},{frontier['arc_2_to_r0_sign']}",
                    "sum_KF_arc_r0_to_2": frontier["sum_KF_arc_r0_to_2"],
                    "sum_KF_arc_2_to_r0": frontier["sum_KF_arc_2_to_r0"],
                    "dominant_arc": "arc_2_to_r0" if abs(sum_neg) > abs(sum_pos) else "arc_r0_to_2",
                    "dominance_ratio_abs": f"{dominance_ratio:.6g}",
                    "dipole_sample": jsonish(dipoles[:8]),
                    "singleton_sample": jsonish(singles[:8]),
                }
            )

    rows.sort(key=lambda row: (int(row["parent_P"]), int(row["n"]), int(row["h"])))
    return rows


def summary_markdown(rows: list[dict[str, object]]) -> str:
    by_row: dict[tuple[int, int], list[dict[str, object]]] = {}
    for row in rows:
        by_row.setdefault((int(row["n"]), int(row["u"])), []).append(row)

    lines = [
        "# Two-Arc Relationship Summary",
        "",
        "This post-process asks what the section 20 data is actually saying before theorem-level interpretation.",
        "",
    ]

    for (n, u), items in sorted(by_row.items()):
        items.sort(key=lambda item: int(item["h"]))
        pi_match_count = sum(int(item["Pi_star_match_flag"]) for item in items)
        c_nonzero_count = sum(int(item["C_star_diff_sign"]) != 0 for item in items)
        dipole_coverages = [Fraction(item["dipole_flip_coverage"]) for item in items]
        dominant_arc_names = sorted({str(item["dominant_arc"]) for item in items})
        arc_counts = sorted(
            {
                str(item["arc_r0_to_2_flip_count"]) + "/" + str(item["arc_2_to_r0_flip_count"])
                for item in items
            }
        )
        lines.append(
            "- "
            f"`({n},{u})`: `Pi_*` match `{pi_match_count}/{len(items)}`, "
            f"`C_*` drift nonzero `{c_nonzero_count}/{len(items)}`, "
            f"dipole coverage range `[{min(dipole_coverages)}, {max(dipole_coverages)}]`, "
            f"dominant arc `{dominant_arc_names}`, flip split `{arc_counts}`"
        )

    lines.append("")
    lines.append("## Read")
    lines.append(
        "- If `Pi_*` is stable but `C_*` drifts, the segment mismatch is affine-offset drift, "
        "not multiplicative transport drift."
    )
    lines.append(
        "- High dipole coverage means the forcing is concentrated in adjacent `1->0, 0->1` "
        "pairs, not diffuse flips."
    )
    lines.append(
        "- A stable dominant arc means the weighted contrast is being driven by one side of "
        "the two-arc cut."
    )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--max-h", type=int, default=3)
    parser.add_argument("--h-values", default="")
    parser.add_argument("--include-rows", default="")
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    include_rows = parse_row_filter(args.include_rows)
    h_values = parse_h_values(args.h_values)
    if h_values is None:
        h_values = tuple(range(0, args.max_h + 1))
    rows = build_rows(
        cases_spec=args.cases,
        h_values=h_values,
        include_rows=include_rows,
    )
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(output_csv, rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows))
    print(f"rows_written={output_csv}")
    print(f"summary_written={output_md}")
    print(f"row_count={len(rows)}")


if __name__ == "__main__":
    main()
