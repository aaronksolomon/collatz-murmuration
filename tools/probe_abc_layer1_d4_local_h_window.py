"""Cheap local D.4 continuation on a small `h = b - p` window."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_ab_sturmian_layer import (
    DEFAULT_CENTERED_GATE,
    DEFAULT_FLOOR_GATE,
    TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12,
    build_branch_repel_core,
    build_row_bundles,
    compute_terminal_carry_core,
    format_factor,
    manual_row_summary,
    selector_metrics,
    terminal_factor_context,
)
from tools.probe_abc_layer1_d3_cylinder import convergent_map, infer_parent, load_catalog_rows
from tools.probe_abc_layer1_falsification import active_cell_intervals_for_candidates

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer1_d4/abc_layer1_d4_local_h_window_20260701"
DEFAULT_ROWS = "4701:2966,19457:12276"


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def parse_rows_spec(spec: str) -> tuple[tuple[int, int], ...]:
    pairs: list[tuple[int, int]] = []
    for chunk in spec.split(","):
        item = chunk.strip()
        if not item:
            continue
        n_text, u_text = item.split(":")
        pairs.append((int(n_text), int(u_text)))
    if not pairs:
        raise ValueError("expected at least one row")
    return tuple(pairs)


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


def terminal_exit_family(analysis: dict[str, object]) -> list[str]:
    families: set[str] = set()
    for node in analysis["node_rows"]:
        if node["g_to_next"] == "":
            continue
        if int(node["bad_cylinder_full_flag"]) == 1:
            families.add("full-bad")
        elif int(node["bad_cylinder_flag"]) == 1:
            families.add("clipped-bad")
        else:
            families.add("separating")
    return sorted(families)


def run_probe(
    *,
    row_pairs: tuple[tuple[int, int], ...],
    max_h: int,
    output_prefix: Path,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    summaries = [
        manual_row_summary(
            n=n,
            u=u,
            row_type="manual-d4-local",
            catalog_notes=f"d4 local h-window row n={n}, u={u}",
        )
        for n, u in row_pairs
    ]
    bundles = build_row_bundles(catalog_items=summaries)
    catalog_rows = load_catalog_rows()
    convergents = convergent_map(catalog_rows)

    detail_path = output_prefix.parent / f"{output_prefix.name}_ledger.csv"
    summary_path = output_prefix.parent / f"{output_prefix.name}_summary.csv"
    if detail_path.exists():
        detail_path.unlink()
    if summary_path.exists():
        summary_path.unlink()

    detail_rows: list[dict[str, object]] = []
    summary_rows: list[dict[str, object]] = []
    started = time.monotonic()

    for index, bundle in enumerate(bundles, start=1):
        n = int(bundle.summary["n"])
        u = int(bundle.summary["u"])
        catalog_match = next((row for row in catalog_rows if row.n == n and row.u == u), None)
        parent = infer_parent(catalog_match, convergents=convergents) if catalog_match is not None else None
        if parent is None:
            raise ValueError(f"no catalog parent for ({n},{u})")
        parent_p, parent_q = parent
        phase = parent_p + 2

        analysis = build_branch_repel_core(
            bundle.rec,
            state_bits=12,
            terminal_radius=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12,
        )
        terminal_core = compute_terminal_carry_core(
            bundle.rec,
            terminal_radius=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12,
        )
        terminal_factor = format_factor(terminal_factor_context(terminal_core, radius=4))
        terminal_exit = terminal_exit_family(analysis)

        row_detail: list[dict[str, object]] = []
        active_exit_families: list[str] = []
        negative_h_values: list[int] = []
        b_sequence: list[int] = []
        r_sequence: list[int] = []
        tau_sequence: list[int] = []
        w_sequence: list[int] = []
        gap_sequence: list[int] = []
        corridor_sequence: list[str] = []

        epsilon_gate = DEFAULT_CENTERED_GATE / n
        for h in range(0, max_h + 1):
            entrance = (phase + h) % n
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
            selector = selector_metrics(
                interval_first=int(interval["first"]),
                interval_last=int(interval["last"]),
                q_residue=0 if int(interval["pow3_odd"]) == 1 else 0,
                q_modulus=int(interval["pow3_odd"]),
            )
            # Reuse the exact harmful-middle shape path for the true residue data.
            from tools.probe_ab_sturmian_layer import harmful_middle_shape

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
                "n": n,
                "u": u,
                "parent_P": parent_p,
                "parent_Q": parent_q,
                "p": phase,
                "entrance": entrance,
                "h": h,
                "B_p": int(interval["pow3_odd"]),
                "r_Q": audit["q_residue"],
                "tau_p": selector["tau_p"],
                "W_p": selector["W_p"],
                "selector_gap": selector["selector_gap"],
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
            if corridor not in active_exit_families:
                active_exit_families.append(corridor)

        append_csv_rows(detail_path, row_detail)
        summary = {
            "n": n,
            "u": u,
            "parent_P": parent_p,
            "parent_Q": parent_q,
            "active_phase": phase,
            "terminal_factor_r4": terminal_factor,
            "terminal_exit_family": jsonish(terminal_exit),
            "active_exit_family": jsonish(sorted(active_exit_families)),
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
        summary_rows.append(summary)
        append_csv_rows(summary_path, [summary])

        elapsed = max(time.monotonic() - started, 1e-9)
        h_range = "-" if not negative_h_values else f"{negative_h_values[0]}..{negative_h_values[-1]}"
        print(
            f"[abc-d4-local-row] n={n} u={u} p={phase} h={h_range} neg={len(negative_h_values)} "
            f"active_exit={summary['active_exit_family']} terminal_exit={summary['terminal_exit_family']} "
            f"rate={index / elapsed:.2f}_rows_per_s",
            file=sys.stderr,
            flush=True,
        )

    return detail_rows, summary_rows


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", default=DEFAULT_ROWS)
    parser.add_argument("--max-h", type=int, default=15)
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows, summary_rows = run_probe(
        row_pairs=parse_rows_spec(args.rows),
        max_h=args.max_h,
        output_prefix=args.output_prefix,
    )
    print(f"ledger_written={args.output_prefix.parent / f'{args.output_prefix.name}_ledger.csv'}")
    print(f"summary_written={args.output_prefix.parent / f'{args.output_prefix.name}_summary.csv'}")
    print(f"ledger_rows={len(rows)}")
    print(f"summary_rows={len(summary_rows)}")


if __name__ == "__main__":
    main()
