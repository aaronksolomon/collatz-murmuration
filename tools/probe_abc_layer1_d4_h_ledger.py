"""D.4 `h = b - p` ledger for the ABC Layer 1 determinant-one cylinder family."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from collections import Counter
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
    build_active_phase_support_rows_from_bundles,
    build_branch_repel_core,
    build_row_bundles,
    compute_terminal_carry_core,
    format_factor,
    manual_row_summary,
    terminal_factor_context,
)
from tools.probe_abc_layer1_d3_cylinder import (
    TARGET_CYLINDER,
    convergent_map,
    infer_parent,
    load_catalog_rows,
)

DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer1_d4/abc_layer1_d4_h_ledger_20260701"
DEFAULT_ROWS = "65:41,149:94,485:306,1539:971,4701:2966,19457:12276"


def jsonish(value: object) -> str:
    """Return a compact JSON string."""
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def parse_rows_spec(spec: str) -> tuple[tuple[int, int], ...]:
    """Parse `n:u,...` row specifications."""
    pairs: list[tuple[int, int]] = []
    for chunk in spec.split(","):
        item = chunk.strip()
        if not item:
            continue
        n_text, u_text = item.split(":")
        n = int(n_text)
        u = int(u_text)
        if n <= 0 or u <= 0:
            raise ValueError("row entries must be positive")
        pairs.append((n, u))
    if not pairs:
        raise ValueError("expected at least one row")
    return tuple(pairs)


def selected_summaries(row_pairs: tuple[tuple[int, int], ...]) -> list[dict[str, object]]:
    """Return manual summaries for the requested rows."""
    return [
        manual_row_summary(
            n=n,
            u=u,
            row_type="manual-d4-ledger",
            catalog_notes=f"d4 h-ledger row n={n}, u={u}",
        )
        for n, u in row_pairs
    ]


def terminal_exit_summary(analysis: dict[str, object]) -> tuple[set[str], int, int, int]:
    """Summarize branch/edge exits from one branch-repel analysis."""
    exit_families: set[str] = set()
    carry_states: set[str] = set()
    bad_state_seen = 0
    bad_edge_seen = 0
    for node in analysis["node_rows"]:
        if node["g_to_next"] == "":
            continue
        carry_states.add(
            f"{node['branch_type']}|{node['s_i']}|{node['g_to_next']}|{node['active_flag']}|"
            f"{node['beta_i_mod']}|{node['Delta_i_mod_b']}"
        )
        if int(node["bad_cylinder_full_flag"]) == 1:
            bad_state_seen = 1
            exit_families.add("full-bad")
        elif int(node["bad_cylinder_flag"]) == 1:
            exit_families.add("clipped-bad")
        else:
            exit_families.add("separating")
    for edge in analysis["edge_rows"]:
        if int(edge["extends_bad"]) == 1:
            bad_edge_seen = 1
    return exit_families, bad_state_seen, bad_edge_seen, len(carry_states)


def contiguous_h_flag(h_values: list[int]) -> int:
    """Return whether `h_values` form a contiguous integer interval."""
    if not h_values:
        return 0
    return int(h_values == list(range(h_values[0], h_values[-1] + 1)))


def build_h_ledger(
    *,
    row_pairs: tuple[tuple[int, int], ...],
    progress_every: int,
    checkpoint_prefix: Path | None = None,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    """Build the exact D.4 per-h ledger and per-row summary."""
    summaries = selected_summaries(row_pairs)
    bundles = build_row_bundles(catalog_items=summaries)

    catalog_rows = load_catalog_rows()
    convergents = convergent_map(catalog_rows)

    ledger_rows: list[dict[str, object]] = []
    summary_rows: list[dict[str, object]] = []
    started = time.monotonic()
    checkpoint_ledger_path = (
        checkpoint_prefix.parent / f"{checkpoint_prefix.name}_ledger.csv"
        if checkpoint_prefix is not None
        else None
    )
    checkpoint_summary_path = (
        checkpoint_prefix.parent / f"{checkpoint_prefix.name}_summary.csv"
        if checkpoint_prefix is not None
        else None
    )

    for index, bundle in enumerate(bundles, start=1):
        n = int(bundle.summary["n"])
        u = int(bundle.summary["u"])
        rows = build_active_phase_support_rows_from_bundles(
            bundles=[bundle],
            entrance_stride=1,
            centered_gate=DEFAULT_CENTERED_GATE,
            floor_gate=DEFAULT_FLOOR_GATE,
            progress_every=progress_every,
        )
        rows = sorted(rows, key=lambda row: int(row["entrance"]))
        if not rows:
            continue

        catalog_match = next(
            (
                row
                for row in catalog_rows
                if row.n == n and row.u == u
            ),
            None,
        )
        parent = infer_parent(catalog_match, convergents=convergents) if catalog_match is not None else None
        parent_p = parent[0] if parent is not None else -1
        parent_q = parent[1] if parent is not None else -1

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
        terminal_exit_families, bad_state_seen, bad_edge_seen, carry_state_count = terminal_exit_summary(
            analysis
        )

        local_contexts = sorted({str(row["local_gap_context"]) for row in rows})
        active_exit_families = sorted(
            {
                str(row["expected_corridor_type"])
                for row in rows
            }
            | (
                {"harmful-middle-nonempty"}
                if any(int(row["harmful_middle_nonempty"]) == 1 for row in rows)
                else set()
            )
        )
        negative_rows = [row for row in rows if int(row["selector_gap"]) < 0]
        negative_h_values: list[int] = []
        b_sequence: list[int] = []
        r_sequence: list[int] = []
        tau_sequence: list[int] = []
        w_sequence: list[int] = []
        gap_sequence: list[int] = []
        corridor_sequence: list[str] = []

        row_ledger_rows: list[dict[str, object]] = []
        for row in negative_rows:
            entrance = int(row["entrance"])
            phase = int(row["p"])
            h = (entrance - phase) % n
            negative_h_values.append(h)
            b_sequence.append(int(row["B_p"]))
            r_sequence.append(int(row["r_Q"]))
            tau_sequence.append(int(row["tau_p"]))
            w_sequence.append(int(row["W_p"]))
            gap_sequence.append(int(row["selector_gap"]))
            corridor_sequence.append(str(row["expected_corridor_type"]))
            row_ledger = {
                "n": n,
                "u": u,
                "parent_P": parent_p,
                "parent_Q": parent_q,
                "p": phase,
                "entrance": entrance,
                "h": h,
                "local_gap_context": row["local_gap_context"],
                "window_type": row["window_type"],
                "expected_corridor_type": row["expected_corridor_type"],
                "B_p": row["B_p"],
                "r_Q": row["r_Q"],
                "tau_p": row["tau_p"],
                "W_p": row["W_p"],
                "selector_gap": row["selector_gap"],
                "harmful_middle_nonempty": row["harmful_middle_nonempty"],
            }
            row_ledger_rows.append(row_ledger)
            ledger_rows.append(row_ledger)

        selector_gap_hist = Counter(int(row["selector_gap"]) < 0 for row in rows)
        row_summary = {
            "n": n,
            "u": u,
            "parent_P": parent_p,
            "parent_Q": parent_q,
            "active_phase": int(rows[0]["p"]),
            "target_cylinder_flag": int(local_contexts == [TARGET_CYLINDER]),
            "unique_local_gap_context_count": len(local_contexts),
            "local_gap_contexts": jsonish(local_contexts),
            "active_exit_family": jsonish(active_exit_families),
            "terminal_factor_r4": terminal_factor,
            "terminal_exit_family": jsonish(sorted(terminal_exit_families)),
            "bad_state_seen": bad_state_seen,
            "bad_edge_seen": bad_edge_seen,
            "carry_state_count": carry_state_count,
            "active_row_count": len(rows),
            "negative_h_count": len(negative_rows),
            "negative_h_start": "" if not negative_h_values else negative_h_values[0],
            "negative_h_end": "" if not negative_h_values else negative_h_values[-1],
            "negative_h_contiguous_flag": contiguous_h_flag(negative_h_values),
            "negative_h_values": jsonish(negative_h_values),
            "negative_B_p_sequence": jsonish(b_sequence),
            "negative_r_Q_sequence": jsonish(r_sequence),
            "negative_tau_sequence": jsonish(tau_sequence),
            "negative_W_p_sequence": jsonish(w_sequence),
            "negative_selector_gap_sequence": jsonish(gap_sequence),
            "negative_corridor_sequence": jsonish(corridor_sequence),
            "negative_selector_hist": jsonish(
                {
                    "negative": selector_gap_hist[True],
                    "nonnegative": selector_gap_hist[False],
                }
            ),
        }
        summary_rows.append(row_summary)
        if checkpoint_ledger_path is not None:
            append_csv_rows(checkpoint_ledger_path, row_ledger_rows)
        if checkpoint_summary_path is not None:
            append_csv_rows(checkpoint_summary_path, [row_summary])
        h_range = "-" if not negative_h_values else f"{negative_h_values[0]}..{negative_h_values[-1]}"
        print(
            f"[abc-d4-row] n={n} u={u} p={row_summary['active_phase']} "
            f"h={h_range} neg={len(negative_rows)} "
            f"active_exit={row_summary['active_exit_family']} "
            f"terminal_exit={row_summary['terminal_exit_family']}",
            file=sys.stderr,
            flush=True,
        )
        if progress_every > 0:
            elapsed = max(time.monotonic() - started, 1e-9)
            print(
                f"[abc-d4] rows={index}/{len(bundles)} ledger={len(ledger_rows)} "
                f"rate={index / elapsed:.2f}_rows_per_s",
                file=sys.stderr,
                flush=True,
            )

    return ledger_rows, summary_rows


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    """Write one CSV output."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else [])
        if rows:
            writer.writeheader()
            writer.writerows(rows)


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    """Append rows to a CSV, writing the header on first creation."""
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
    parser.add_argument("--rows", default=DEFAULT_ROWS)
    parser.add_argument("--progress-every", type=int, default=2)
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    row_pairs = parse_rows_spec(args.rows)
    prefix = args.output_prefix
    ledger_path = prefix.parent / f"{prefix.name}_ledger.csv"
    summary_path = prefix.parent / f"{prefix.name}_summary.csv"
    if ledger_path.exists():
        ledger_path.unlink()
    if summary_path.exists():
        summary_path.unlink()
    ledger_rows, summary_rows = build_h_ledger(
        row_pairs=row_pairs,
        progress_every=args.progress_every,
        checkpoint_prefix=prefix,
    )
    write_csv(ledger_path, ledger_rows)
    write_csv(summary_path, summary_rows)
    print(f"ledger_written={ledger_path}")
    print(f"summary_written={summary_path}")
    print(f"ledger_rows={len(ledger_rows)}")
    print(f"summary_rows={len(summary_rows)}")


if __name__ == "__main__":
    main()
