"""Targeted minimum-phase diagnostic for the Layer 2 parent-anchor profile."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import recurrence_rho_vector
from collatz.cycles import cycle_denominator, uniform_ab_parity_vector
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_h_values, parse_row_filter
from tools.probe_abc_layer2_p2_slack_difference import defect_delta_parameter
from tools.probe_abc_layer15_p5_normalized_interface import local_word_for_support_index
from tools.probe_floor_phase_selector import ab_support_positions

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer2/min_phase_parent_anchor_panel_20260703"
DEFAULT_CASES = (
    "149:94:84:53,"
    "485:306:84:53,"
    "1539:971:1054:665,"
    "4701:2966:1054:665,"
    "19457:12276:1054:665,"
    "1997:1259:84:53,"
    "3929:2477:84:53,"
    "7205:4545:84:53"
)


@dataclass(frozen=True)
class LightRowStatic:
    rho_values: tuple[int, ...]
    denominator: int
    floor_numerator: int
    active_wells: tuple[int, ...]
    support_positions: tuple[int, ...]


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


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


def cyclic_distance(n: int, a: int, b: int) -> int:
    forward = (a - b) % n
    backward = (b - a) % n
    return min(forward, backward)


def nearest_min_phase(n: int, p: int, phases: tuple[int, ...]) -> int:
    return min(phases, key=lambda phase: (cyclic_distance(n, phase, p), (phase - p) % n))


def nearest_support_index(n: int, u: int, target_q: int) -> int:
    support_positions = build_light_row_static(n, u).support_positions
    return min(
        range(len(support_positions)),
        key=lambda index: (abs(target_q - support_positions[index]), index),
    )


@lru_cache(maxsize=None)
def build_light_row_static(n: int, u: int) -> LightRowStatic:
    word = uniform_ab_parity_vector(n, u)
    rho_values = recurrence_rho_vector(word)
    denominator = cycle_denominator(word)
    floor_numerator = min(rho_values)
    active_wells = tuple(index for index, value in enumerate(rho_values) if value == floor_numerator)
    support_positions = tuple(ab_support_positions(n, u))
    return LightRowStatic(
        rho_values=rho_values,
        denominator=denominator,
        floor_numerator=floor_numerator,
        active_wells=active_wells,
        support_positions=support_positions,
    )


def build_rows(
    *,
    cases_spec: str,
    h_values: tuple[int, ...],
    include_rows: set[tuple[int, int]] | None,
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for n, u, parent_p, parent_q in parse_cases_spec(cases_spec):
        if include_rows is not None and (n, u) not in include_rows:
            continue
        row_static = build_light_row_static(n, u)
        p = parent_p + 2
        defect = parent_q * n - parent_p * u
        delta_param = defect_delta_parameter(defect=defect, parent_p=parent_p)
        margin_m = 8 * u - 5 * n
        support_index = nearest_support_index(n, u, p - 1)
        local_word = local_word_for_support_index(n, u, support_index=support_index)

        for h in h_values:
            b = (p + h) % n
            m_a = Fraction(row_static.floor_numerator, row_static.denominator)
            min_phases = tuple((phase - b) % n for phase in row_static.active_wells)
            nearest_phase = nearest_min_phase(n, p, min_phases)
            x_2 = Fraction(row_static.rho_values[(2 + b) % n], row_static.denominator)
            x_p = Fraction(row_static.rho_values[(p + b) % n], row_static.denominator)

            rows.append(
                {
                    "n": n,
                    "u": u,
                    "parent_P": parent_p,
                    "parent_Q": parent_q,
                    "Delta": "" if delta_param is None else delta_param,
                    "h": h,
                    "b": b,
                    "p": p,
                    "min_phase_count": len(min_phases),
                    "min_phases": jsonish(min_phases),
                    "min_phase_nearest_to_p": nearest_phase,
                    "min_phase_minus_p_mod_n": (nearest_phase - p) % n,
                    "is_p_min": int(p in min_phases),
                    "is_p_adjacent_min_radius_1": int(any(cyclic_distance(n, phase, p) <= 1 for phase in min_phases)),
                    "is_p_adjacent_min_radius_3": int(any(cyclic_distance(n, phase, p) <= 3 for phase in min_phases)),
                    "x_2_minus_m_A": fraction_text(x_2 - m_a),
                    "x_p_minus_m_A": fraction_text(x_p - m_a),
                    "m_A": fraction_text(m_a),
                    "x_2": fraction_text(x_2),
                    "x_p": fraction_text(x_p),
                    "local_word_at_p_minus_1": local_word,
                    "delta": defect,
                    "M": margin_m,
                    "right_margin_M_minus_delta": margin_m - defect,
                }
            )
    rows.sort(key=lambda row: (int(row["parent_P"]), int(row["parent_Q"]), int(row["delta"]), int(row["h"])))
    return rows


def summary_markdown(rows: list[dict[str, object]]) -> str:
    by_row: dict[tuple[int, int], list[dict[str, object]]] = {}
    for row in rows:
        key = (int(row["n"]), int(row["u"]))
        by_row.setdefault(key, []).append(row)

    det_lines: list[str] = []
    pos_lines: list[str] = []
    h0_lines: list[str] = []
    h0_offset_counts: dict[int, int] = {}
    for (n, u), items in sorted(by_row.items()):
        delta = int(items[0]["delta"])
        p_hits = sum(int(item["is_p_min"]) for item in items)
        r1_hits = sum(int(item["is_p_adjacent_min_radius_1"]) for item in items)
        r3_hits = sum(int(item["is_p_adjacent_min_radius_3"]) for item in items)
        offsets = sorted({int(item["min_phase_minus_p_mod_n"]) for item in items})
        h0_row = next(item for item in items if int(item["h"]) == 0)
        h0_offset = int(h0_row["min_phase_minus_p_mod_n"])
        h0_offset_counts[h0_offset] = h0_offset_counts.get(h0_offset, 0) + 1
        line = (
            f"- `({n},{u})`: p-min `{p_hits}/{len(items)}`, "
            f"radius-1 `{r1_hits}/{len(items)}`, radius-3 `{r3_hits}/{len(items)}`, "
            f"h=0 nearest offset `{h0_offset}`, full sampled offset range "
            f"`{offsets[0]}..{offsets[-1]}`"
        )
        h0_lines.append(
            f"- `({n},{u})`: `h=0` nearest min phase `{h0_row['min_phase_nearest_to_p']}`, "
            f"offset `{h0_offset}`, min-phase count `{h0_row['min_phase_count']}`"
        )
        if delta == 1:
            det_lines.append(line)
        else:
            pos_lines.append(line)

    determinant_rows = [items for items in by_row.values() if int(items[0]["delta"]) == 1]
    positive_rows = [items for items in by_row.values() if int(items[0]["delta"]) != 1]

    determinant_all_p = all(int(item["is_p_min"]) == 1 for items in determinant_rows for item in items)
    determinant_any_r3 = all(
        any(int(item["is_p_adjacent_min_radius_3"]) == 1 for item in items)
        for items in determinant_rows
    )
    positive_any_p = any(int(item["is_p_min"]) == 1 for items in positive_rows for item in items)
    positive_any_r3 = any(
        int(item["is_p_adjacent_min_radius_3"]) == 1
        for items in positive_rows
        for item in items
    )

    repeated_h0_offsets = sorted(offset for offset, count in h0_offset_counts.items() if count >= 2)
    locality_read = (
        "The data is consistent with a local `2 -> p` explanation."
        if determinant_all_p and positive_any_r3
        else (
            "The data points to a global minimum-location issue rather than a "
            "purely local `2 -> p` segment explanation."
        )
    )
    determinant_answer = (
        "Yes on all sampled determinant-one cases."
        if determinant_all_p
        else "No, not on all sampled determinant-one cases."
    )
    positive_change = (
        "Yes. Positive-defect rows differ from the determinant-one baselines on the sampled panel."
        if positive_any_p != determinant_all_p or positive_any_r3 != determinant_any_r3
        else "No clear change appears on the sampled panel."
    )

    lines = [
        "# Minimum-Phase Parent-Anchor Panel",
        "",
        (
            "Convention: for each row and sampled `h`, the AB fixed-point "
            "profile is read in the entrance frame `b = p + h (mod n)`, so "
            "`x_2` and `x_p` are shifted-profile coordinates in the same "
            "frame used by the Layer 2 parent-anchor panels."
        ),
        "",
        "## Answers",
        "",
        "1. Is `m_A` attained at `p` on determinant-one baseline rows?",
        f"   {determinant_answer}",
        "",
        "2. Is `m_A` attained near `p`, within radius 1 or 3?",
        f"   Determinant-one rows within radius 3 on every sampled row: {'yes' if determinant_any_r3 else 'no'}.",
        f"   Positive-defect rows ever within radius 3 on sampled data: {'yes' if positive_any_r3 else 'no'}.",
        "",
        "3. Does the answer change on positive-defect rows?",
        f"   {positive_change}",
        "",
        (
        "4. Is `y_2 = x_2 - m_A` plausibly local to the segment `2 -> p`, "
            "or does it depend on a global minimum elsewhere?"
        ),
        f"   {locality_read}",
        "",
        (
            "5. If minimum phase is elsewhere, identify any repeated pattern "
            "or finite family relative to `p` / support coordinates."
        ),
        (
            "   Because the entrance-frame profile is a rigid rotation, the "
            "`h`-dependence mainly shifts the minimum phase by `-h`. The "
            "stable row-level datum is the `h=0` offset. Repeated `h=0` "
            f"nearest-offsets appearing on at least two sampled rows: `{repeated_h0_offsets}`."
        ),
        "",
        "## H0 Offsets",
        *h0_lines,
        "",
        "## Determinant-One Rows",
        *det_lines,
        "",
        "## Positive-Defect Rows",
        *pos_lines,
    ]
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", default=DEFAULT_CASES)
    parser.add_argument("--max-h", type=int, default=64)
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
    csv_path = args.output_prefix.parent / f"{args.output_prefix.name}.csv"
    summary_path = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(csv_path, rows)
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(summary_markdown(rows))

    print(f"panel_written={csv_path}")
    print(f"summary_written={summary_path}")
    print(f"row_count={len(rows)}")


if __name__ == "__main__":
    main()
