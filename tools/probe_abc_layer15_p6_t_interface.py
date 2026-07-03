"""Targeted Layer 1.5 endpoint-interface probe for dominant lower winners."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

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
    active_window_type,
    build_transport_table_to_entrance,
    harmful_middle_shape,
    selector_metrics,
    source_family,
)
from tools.probe_abc_layer1_falsification import active_cell_intervals_for_candidates
from tools.probe_floor_phase_selector import ab_support_positions

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer15_p6/abc_layer15_p6_t_interface_20260702"
DEFAULT_NEGATIVE_SUMMARY_PATHS = (
    "working_data/abc_layer1_d4/abc_layer1_d4_h_ledger_20260701_summary.csv,"
    "working_data/abc_layer15_p5/abc_layer15_p5_normalized_interface_20260702_rows.csv"
)
DEFAULT_POSDEF_ROW_PATHS = (
    "working_data/abc_layer15_p5/abc_layer15_p5_normalized_interface_20260702_rows.csv,"
    "working_data/abc_layer15_p5/abc_layer15_p5_exact_high_84_20260702_rows.csv,"
    "working_data/abc_layer15_p5/abc_layer15_p5_exact_high_1054_20260702_rows.csv,"
    "working_data/abc_layer15_p5/abc_layer15_p5_posdef_h63_20260702_rows.csv"
)


@dataclass(frozen=True)
class NegativeCase:
    n: int
    u: int
    parent_p: int
    parent_j: int
    phase: int
    determinant_defect: int
    negative_h_values: tuple[int, ...]
    source_file: str
    row_group: str


@dataclass(frozen=True)
class CheckedPositiveRow:
    n: int
    u: int
    parent_p: int
    parent_j: int
    determinant_defect: int
    branch_label: str
    negative_h_count: int
    source_file: str


def parse_csv_path_list(spec: str) -> tuple[Path, ...]:
    paths: list[Path] = []
    for chunk in spec.split(","):
        item = chunk.strip()
        if item:
            paths.append(Path(item))
    if not paths:
        raise ValueError("expected at least one CSV path")
    return tuple(paths)


def parse_json_int_list(value: str) -> tuple[int, ...]:
    if not value.strip():
        return ()
    loaded = json.loads(value)
    if not isinstance(loaded, list):
        raise ValueError(f"expected list payload, got {type(loaded)!r}")
    return tuple(int(item) for item in loaded)


def parse_row_filter(spec: str) -> set[tuple[int, int]] | None:
    item = spec.strip()
    if not item:
        return None
    pairs: set[tuple[int, int]] = set()
    for chunk in item.split(","):
        entry = chunk.strip()
        if not entry:
            continue
        n_text, u_text = entry.split(":")
        pairs.add((int(n_text), int(u_text)))
    return pairs or None


def fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def local_word_for_support_index(n: int, u: int, *, support_index: int, radius: int = 3) -> str:
    start = max(0, support_index - radius)
    stop = min(u, support_index + radius + 1)
    gaps = [((j + 1) * n) // u - (j * n) // u for j in range(start, stop)]
    return "-".join(str(value) for value in gaps)


def winning_phase_from_source(source: str | None, *, family_hint: str) -> tuple[int, ...]:
    if not source:
        return ()
    phases: list[int] = []
    for token in source.split(";"):
        bits = token.split(":")
        if len(bits) < 3:
            continue
        if bits[0] != family_hint:
            continue
        if not bits[2].startswith("t"):
            continue
        phases.append(int(bits[2][1:]))
    return tuple(dict.fromkeys(phases))


def compute_determinant_defect(*, n: int, u: int, parent_p: int, parent_j: int) -> int:
    return parent_j * n - parent_p * u


def read_negative_cases(
    summary_paths: tuple[Path, ...],
    *,
    include_rows: set[tuple[int, int]] | None,
) -> tuple[NegativeCase, ...]:
    cases: dict[tuple[int, int], NegativeCase] = {}
    for path in summary_paths:
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                negative_h_values = parse_json_int_list(row["negative_h_values"])
                if not negative_h_values:
                    continue
                n = int(row["n"])
                u = int(row["u"])
                if include_rows is not None and (n, u) not in include_rows:
                    continue
                parent_p = int(row["parent_P"])
                parent_j = int(row.get("parent_Q") or row.get("parent_J") or "0")
                phase = int(row.get("active_phase") or row.get("support_phase") or str(parent_p + 2))
                determinant_defect_text = row.get("determinant_defect", "").strip()
                determinant_defect = (
                    int(determinant_defect_text)
                    if determinant_defect_text
                    else compute_determinant_defect(n=n, u=u, parent_p=parent_p, parent_j=parent_j)
                )
                row_group = "determinant-one baseline" if determinant_defect == 1 else "positive-defect same-cylinder"
                cases[(n, u)] = NegativeCase(
                    n=n,
                    u=u,
                    parent_p=parent_p,
                    parent_j=parent_j,
                    phase=phase,
                    determinant_defect=determinant_defect,
                    negative_h_values=negative_h_values,
                    source_file=str(path),
                    row_group=row_group,
                )
    if not cases:
        raise ValueError("no negative-selector cases found in the supplied summaries")
    return tuple(cases[key] for key in sorted(cases))


def read_checked_positive_rows(row_paths: tuple[Path, ...]) -> tuple[CheckedPositiveRow, ...]:
    rows: dict[tuple[int, int], CheckedPositiveRow] = {}
    for path in row_paths:
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                determinant_defect = int(row["determinant_defect"])
                if determinant_defect <= 1:
                    continue
                negative_h_count = int(row["negative_h_count"])
                rows[(int(row["n"]), int(row["u"]))] = CheckedPositiveRow(
                    n=int(row["n"]),
                    u=int(row["u"]),
                    parent_p=int(row["parent_P"]),
                    parent_j=int(row["parent_J"]),
                    determinant_defect=determinant_defect,
                    branch_label=row["branch_label"],
                    negative_h_count=negative_h_count,
                    source_file=str(path),
                )
    return tuple(rows[key] for key in sorted(rows))


def build_row_record(case: NegativeCase, *, h: int) -> dict[str, object]:
    word = uniform_ab_parity_vector(case.n, case.u)
    profile = cyclic_cocycle_profile(word)
    entrance = (case.phase + h) % case.n
    epsilon = DEFAULT_CENTERED_GATE / case.n
    intervals = active_cell_intervals_for_candidates(
        word,
        entrance=entrance,
        ab_values=profile.fixed_points,
        ab_floor=profile.floor_coordinate,
        floor_gate=DEFAULT_FLOOR_GATE,
        epsilon=epsilon,
        candidates=(case.phase,),
    )
    if len(intervals) != 1:
        raise ValueError(f"expected exactly one interval for row ({case.n},{case.u}) h={h}, got {len(intervals)}")
    interval = intervals[0]
    ell_p = int(interval["ell"])
    o_p = int(interval["odd"])
    c_p = int(interval["offset"])
    pi_p = int(interval["pow3_odd"])
    alpha_p = int(interval["first"])
    beta_p = int(interval["last"])
    width = beta_p - alpha_p + 1
    audit = harmful_middle_shape(
        interval_first=alpha_p,
        interval_last=beta_p,
        ell=ell_p,
        odd=o_p,
        offset=c_p,
    )
    selector = selector_metrics(
        interval_first=alpha_p,
        interval_last=beta_p,
        q_residue=audit["q_residue"],
        q_modulus=audit["q_modulus"],
    )
    lower_source = str(interval["lower_source"]) if interval["lower_source"] is not None else ""
    upper_source = str(interval["upper_source"]) if interval["upper_source"] is not None else ""
    winning_lower_type = source_family(lower_source or None)
    winning_upper_type = source_family(upper_source or None)
    winning_lower_phase_values = ()
    if "center" in winning_lower_type:
        winning_lower_phase_values = winning_phase_from_source(lower_source, family_hint="center")
    elif "order" in winning_lower_type:
        winning_lower_phase_values = winning_phase_from_source(lower_source, family_hint="order")
    winning_t = winning_lower_phase_values[0] if winning_lower_phase_values else None

    ell_t = ""
    o_t = ""
    c_t = ""
    pi_t = ""
    x_t = ""
    h_t = ""
    a_pt = ""
    b_pt = ""
    phi_z_pt = ""
    if winning_t is not None:
        transports = build_transport_table_to_entrance(word, entrance=entrance)
        t_entry = transports[winning_t]
        ell_t_int = int(t_entry.ell)
        o_t_int = int(t_entry.odd)
        c_t_int = int(t_entry.offset)
        pi_t_int = int(t_entry.pow3_odd)
        x_t_frac = Fraction(profile.fixed_points[winning_t])
        h_t_frac = (x_t_frac - profile.floor_coordinate) - epsilon * profile.floor_coordinate
        ell_t = ell_t_int
        o_t = o_t_int
        c_t = c_t_int
        pi_t = pi_t_int
        x_t = fraction_text(x_t_frac)
        h_t = fraction_text(h_t_frac)
        a_pt_int = (1 << ell_t_int) * pi_p - (1 << ell_p) * pi_t_int
        b_pt_int = -c_t_int * pi_p + c_p * pi_t_int
        phi_z_frac = Fraction(a_pt_int * beta_p + b_pt_int, 1) - Fraction(pi_t_int * pi_p, 1) * h_t_frac
        a_pt = a_pt_int
        b_pt = b_pt_int
        phi_z_pt = fraction_text(phi_z_frac)

    support_positions = ab_support_positions(case.n, case.u)
    support_point = case.phase - 1
    support_adjacent = support_point in support_positions
    support_index = ""
    q_j = ""
    d_j = ""
    wall_delta = ""
    margin_m = 8 * case.u - 5 * case.n
    local_word = ""
    wall_class = "outside"
    if support_adjacent:
        support_index_int = support_positions.index(support_point)
        q_j_int = support_positions[support_index_int]
        d_j_int = support_index_int * case.n - q_j_int * case.u
        wall_delta_int = d_j_int - (case.n - case.u)
        support_index = support_index_int
        q_j = q_j_int
        d_j = d_j_int
        wall_delta = wall_delta_int
        local_word = local_word_for_support_index(case.n, case.u, support_index=support_index_int)
        if 3 * case.u - 2 * case.n <= wall_delta_int < 0:
            wall_class = "left-neighbor"
        elif 0 <= wall_delta_int < margin_m:
            wall_class = "active-main"
        elif margin_m <= wall_delta_int < 5 * case.u - 3 * case.n:
            wall_class = "right-neighbor"
        else:
            wall_class = "outside"

    return {
        "row_group": case.row_group,
        "source_file": case.source_file,
        "n": case.n,
        "u": case.u,
        "entrance_b": entrance,
        "phase_p": case.phase,
        "h": h,
        "window_type": active_window_type(
            width=width,
            lower_source=lower_source or None,
            upper_source=upper_source or None,
        ),
        "selector_gap": int(selector["selector_gap"]),
        "harmful_middle_nonempty": int(selector["harmful_middle_nonempty"]),
        "winning_lower_type": winning_lower_type,
        "winning_lower_phase_t": "" if winning_t is None else winning_t,
        "winning_lower_phase_t_values": "" if not winning_lower_phase_values else jsonish(winning_lower_phase_values),
        "winning_upper_type": winning_upper_type,
        "winning_upper_is_cap": int(winning_upper_type == "cap"),
        "alpha_p": alpha_p,
        "beta_p": beta_p,
        "winning_lower_source": lower_source,
        "winning_upper_source": upper_source,
        "ell_p": ell_p,
        "o_p": o_p,
        "c_p": c_p,
        "Pi_p": pi_p,
        "ell_t": ell_t,
        "o_t": o_t,
        "c_t": c_t,
        "Pi_t": pi_t,
        "x_t": x_t,
        "h_t": h_t,
        "m_A": fraction_text(Fraction(profile.floor_coordinate)),
        "epsilon": fraction_text(epsilon),
        "A_pt": a_pt,
        "B_pt": b_pt,
        "PhiZ_pt": phi_z_pt,
        "support_adjacent_flag": int(support_adjacent),
        "support_index_j": support_index,
        "q_j": q_j,
        "d_j": d_j,
        "wall_delta": wall_delta,
        "M": margin_m,
        "local_radius3_word_at_j": local_word,
        "wall_class": wall_class,
        "parent_P": case.parent_p,
        "parent_J": case.parent_j,
        "determinant_defect": case.determinant_defect,
        "determinant_defect_eq_1": int(case.determinant_defect == 1),
        "defect_times_J_lt_u": int(case.determinant_defect * case.parent_j < case.u),
    }


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def build_summary_markdown(
    *,
    csv_path: Path,
    rows: list[dict[str, object]],
    checked_positive_rows: tuple[CheckedPositiveRow, ...],
) -> str:
    lower_center_cap_count = sum(
        int(row["winning_lower_type"] == "center" and row["winning_upper_type"] == "cap")
        for row in rows
    )
    upper_cap_count = sum(int(row["winning_upper_type"] == "cap") for row in rows)
    distinct_t_offsets = sorted(
        {
            int(row["winning_lower_phase_t"]) - int(row["phase_p"])
            for row in rows
            if str(row["winning_lower_phase_t"]).strip()
        }
    )
    phi_nonnegative = sum(
        int(Fraction(str(row["PhiZ_pt"])) >= 0)
        for row in rows
        if str(row["PhiZ_pt"]).strip()
    )
    phi_count = sum(int(bool(str(row["PhiZ_pt"]).strip())) for row in rows)
    support_adjacent_count = sum(int(row["support_adjacent_flag"]) for row in rows)
    support_points_all = int(support_adjacent_count == len(rows))
    wall_class_counts = Counter(str(row["wall_class"]) for row in rows)
    baseline_rows = [row for row in rows if row["row_group"] == "determinant-one baseline"]
    posdef_rows = [row for row in rows if row["row_group"] == "positive-defect same-cylinder"]

    positive_zero_rows = [row for row in checked_positive_rows if row.negative_h_count == 0]
    positive_nonzero_rows = [row for row in checked_positive_rows if row.negative_h_count > 0]

    lines = [
        "# ABC Layer 1.5 P6 T-Interface Probe",
        "",
        "Date: 2026-07-02",
        "",
        (
            "Scope: targeted exact-cell recomputation for already observed "
            "negative-selector cells, plus separation of the generated "
            "positive-defect same-cylinder rows."
        ),
        "",
        f"Data CSV: `{csv_path}`",
        "",
        "## Counts",
        "",
        f"- negative-selector active cells analyzed: `{len(rows)}`",
        f"- determinant-one baseline cells: `{len(baseline_rows)}`",
        f"- positive-defect same-cylinder cells: `{len(posdef_rows)}`",
        f"- `winning_lower_type == center` and `winning_upper_type == cap`: `{lower_center_cap_count} / {len(rows)}`",
        f"- `winning_upper_type == cap`: `{upper_cap_count} / {len(rows)}`",
        f"- `PhiZ_pt >= 0` on rows with a comparison phase `t`: `{phi_nonnegative} / {phi_count}`",
        f"- `p-1` is an AB support point: `{support_adjacent_count} / {len(rows)}`",
        "",
        "## Distinct T Offsets",
        "",
        f"- distinct `t-p` values: `{jsonish(distinct_t_offsets)}`",
        "",
        "## Support Adjacency Read",
        "",
        f"- all negative-selector cells are support-adjacent: `{support_points_all}`",
        f"- wall-class counts: `{jsonish(dict(sorted(wall_class_counts.items())))}`",
        "",
        "## Baseline Versus Positive-Defect",
        "",
        (
            "- determinant-one baseline negative cells came from rows: "
            f"`{jsonish(sorted({(int(r['n']), int(r['u'])) for r in baseline_rows}))}`"
        ),
        (
            "- positive-defect same-cylinder negative cells came from rows: "
            f"`{jsonish(sorted({(int(r['n']), int(r['u'])) for r in posdef_rows}))}`"
        ),
        (
            "- generated positive-defect same-cylinder rows with zero negative cells: "
            f"`{jsonish([(r.n, r.u, r.determinant_defect, r.branch_label) for r in positive_zero_rows])}`"
        ),
    ]
    if positive_nonzero_rows:
        lines.append(
            "- generated positive-defect rows with observed negative cells: "
            f"`{jsonish([(r.n, r.u, r.determinant_defect) for r in positive_nonzero_rows])}`"
        )
    else:
        lines.append(
            "- among the generated positive-defect rows used as the current comparison "
            "panel, all non-baseline P5 exact rows had `negative_h_count = 0`"
        )
    lines.extend(
        [
            "",
            "## Probe-Limited Read",
            "",
            (
                "- This probe only tests the endpoint-winner / comparison-phase "
                "interface and the support-adjacency bridge."
            ),
            (
                "- `PhiZ_pt >= 0` is reported only on emitted negative-selector "
                "cells with a recorded lower comparison phase `t`; this is not "
                "a converse non-emission test."
            ),
            "- No carry or selector-exclusion conclusion is drawn here.",
        ]
    )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--negative-summary-paths", default=DEFAULT_NEGATIVE_SUMMARY_PATHS)
    parser.add_argument("--positive-row-paths", default=DEFAULT_POSDEF_ROW_PATHS)
    parser.add_argument("--include-rows", default="")
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    include_rows = parse_row_filter(args.include_rows)
    negative_cases = read_negative_cases(
        parse_csv_path_list(args.negative_summary_paths),
        include_rows=include_rows,
    )
    checked_positive_rows = read_checked_positive_rows(parse_csv_path_list(args.positive_row_paths))
    rows: list[dict[str, object]] = []
    for case_index, case in enumerate(negative_cases, start=1):
        print(
            f"[p6-case-start] {case_index}/{len(negative_cases)} "
            f"n={case.n} u={case.u} neg_h={len(case.negative_h_values)} "
            f"source={case.source_file}",
            file=sys.stderr,
            flush=True,
        )
        for h in case.negative_h_values:
            rows.append(build_row_record(case, h=h))
            print(
                f"[p6-cell] n={case.n} u={case.u} h={h} rows={len(rows)}",
                file=sys.stderr,
                flush=True,
            )

    rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"])))
    csv_path = args.output_prefix.parent / f"{args.output_prefix.name}_cells.csv"
    summary_path = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(csv_path, rows)
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(
        build_summary_markdown(csv_path=csv_path, rows=rows, checked_positive_rows=checked_positive_rows),
        encoding="utf-8",
    )
    print(f"cells_written={csv_path}")
    print(f"summary_written={summary_path}")
    print(f"negative_case_count={len(negative_cases)}")
    print(f"cell_count={len(rows)}")
    print(f"checked_positive_rows={len(checked_positive_rows)}")


if __name__ == "__main__":
    main()
