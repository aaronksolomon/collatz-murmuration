"""Survivor funnel sweep runner for the Integer Admissibility Program.

Runs the survivor funnel over a deterministic (B, L) grid for one or more
rows, records each run, and emits an aggregate sweep CSV alongside the
per-run files produced by probe_survivor_funnel.

B policy ("v_log2_centered")
-----------------------------
  B_center = max(8, min(B_max, floor(log2(v)) + 12))

  where v = n - u and B_max depends on n to keep runtimes manageable:
    n <= 10_000  → B_max = 28
    n <= 100_000 → B_max = 22
    else         → B_max = 14

  B_offsets = [-4, -2, 0, 2, 4, 8]   (clipped to [4, B_max])

L policy ("B_plus_offset")
---------------------------
  L = B + L_offset   for L_offsets = [4, 8, 12]
  L is further capped at min(L, v) since v = n-u is the natural suffix length.

Row replacement note
--------------------
  Rows with 2^n - 3^u <= 0 (negative denominator) have no positive integer
  cycle candidates and are skipped automatically.  Suggested replacements for
  invalid memo rows:
    (217, 137)    → (233, 147)   [valid near-convergent, epsilon ≈ 0.011]
    (12392, 7819) → (1024, 646)  [valid medium row, in working_data]

Output
------
  working_data/survivor_ledgers/survivor_funnel_{n}_{u}_B{B}_L{L}.csv
  working_data/survivor_ledgers/survivor_funnel_{n}_{u}_B{B}_L{L}.json
  working_data/survivor_ledgers/survivor_funnel_{n}_{u}_B{B}_L{L}.md
  working_data/survivor_ledgers/survivor_funnel_sweep_{n}_{u}.csv

Usage
-----
  # Interactive (single row, small B):
  uv run python tools/run_survivor_funnel_sweep.py --row 89 56

  # Detached in a screen session (large row, full sweep):
  screen -dmS funnel_233 /bin/zsh -c '
    uv run python tools/run_survivor_funnel_sweep.py --row 233 147 \
      --progress-every 200000 \
      > working_data/funnel_233_147_sweep.stdout.log \
      2> working_data/funnel_233_147_sweep.stderr.log
  '

  # Multiple rows in one invocation:
  uv run python tools/run_survivor_funnel_sweep.py \
    --row 89 56 --row 233 147 --row 1024 646
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import math
import sys
import time
from dataclasses import asdict
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_survivor_funnel import (
    DEFAULT_CENTERED_GATE,
    DEFAULT_FLOOR_GATE,
    FunnelCounts,
    FunnelParams,
    Row,
    RowProfile,
    _stem,
    build_row_profile,
    compute_epsilon,
    run_funnel,
    write_csv,
    write_json,
    write_markdown,
)


# ---------------------------------------------------------------------------
# B / L policy
# ---------------------------------------------------------------------------


def b_max_for_row(row: Row) -> int:
    """Return the per-row B cap based on n to keep runtimes manageable."""
    if row.n <= 10_000:
        return 28
    if row.n <= 100_000:
        return 22
    return 14


def compute_b_center(row: Row) -> int:
    """Return B_center = max(8, min(B_max, floor(log2(v)) + 12))."""
    v = row.v
    if v < 2:
        log2v = 0
    else:
        log2v = int(math.floor(math.log2(v)))
    b_max = b_max_for_row(row)
    return max(8, min(b_max, log2v + 12))


B_OFFSETS = [-4, -2, 0, 2, 4, 8]
L_OFFSETS = [4, 8, 12]


def compute_b_list(row: Row, *, b_center: int | None = None) -> list[int]:
    """Return deduplicated, sorted list of B values for the sweep."""
    bc = b_center if b_center is not None else compute_b_center(row)
    b_max = b_max_for_row(row)
    return sorted(set(max(4, min(b_max, bc + offset)) for offset in B_OFFSETS))


def compute_l_for_b(b: int, row: Row) -> list[int]:
    """Return L values for a given B, capped at v."""
    v = row.v
    return sorted(set(min(v, b + lo) for lo in L_OFFSETS))


# ---------------------------------------------------------------------------
# Sweep runner
# ---------------------------------------------------------------------------


def sweep_row(
    row: Row,
    *,
    floor_gate: float,
    centered_gate: float,
    out_dir: Path,
    progress_every: int,
    b_list: list[int] | None = None,
    b_center: int | None = None,
) -> list[FunnelCounts]:
    """Run the full (B, L) sweep for one row; return list of FunnelCounts."""
    n, u = row.n, row.u
    bc = b_center if b_center is not None else compute_b_center(row)
    bl = b_list if b_list is not None else compute_b_list(row, b_center=bc)

    epsilon = compute_epsilon(n, u)
    print(
        f"\n{'='*60}\n"
        f"[sweep] row=({n},{u}) v={row.v} eps={epsilon:.6f}\n"
        f"  B_center={bc} B_list={bl} B_max={b_max_for_row(row)}\n"
        f"{'='*60}",
        file=sys.stderr,
    )

    # Build the row profile once — expensive for large n (O(n²/64) GMP ops).
    # Reused across all (B, L) iterations to avoid redundant computation.
    profile: RowProfile = build_row_profile(row, out=sys.stderr)

    all_counts: list[FunnelCounts] = []

    for B in bl:
        l_list = compute_l_for_b(B, row)
        for L in l_list:
            b_offset = B - bc
            l_offset = L - B

            params = FunnelParams(
                B=B,
                L=L,
                floor_gate=floor_gate,
                centered_gate=centered_gate,
                b_policy="v_log2_centered",
                b_center=bc,
                b_offset=b_offset,
                l_policy="B_plus_offset",
                l_offset=l_offset,
            )

            print(
                f"\n[sweep] --- B={B} L={L} (b_offset={b_offset:+d} l_offset={l_offset:+d}) ---",
                file=sys.stderr,
            )
            t0 = time.perf_counter()
            counts, floor_records = run_funnel(
                row, params, row_profile=profile, progress_every=progress_every
            )
            elapsed = time.perf_counter() - t0

            stem = _stem(n, u, B, L)
            write_csv(counts, out_dir / f"{stem}.csv")
            write_json(counts, out_dir / f"{stem}.json")
            write_markdown(counts, out_dir / f"{stem}.md", floor_records)

            all_counts.append(counts)
            print(
                f"[sweep] B={B} L={L} → low={counts.low_entry_singleton_records} "
                f"floor={counts.floor_pass} hse={counts.hse} "
                f"shield_nr={counts.shield_no_ridge} "
                f"elapsed={elapsed:.1f}s",
                file=sys.stderr,
            )

    return all_counts


def write_sweep_csv(all_counts: list[FunnelCounts], path: Path) -> None:
    """Write all-runs aggregate CSV for one row."""
    if not all_counts:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(asdict(all_counts[0]).keys())
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for counts in all_counts:
            writer.writerow(asdict(counts))
    print(f"[sweep] aggregate CSV → {path}", file=sys.stderr)


def print_sweep_summary(all_counts: list[FunnelCounts]) -> None:
    if not all_counts:
        return
    c0 = all_counts[0]
    print(
        f"\n{'='*60}\n"
        f"SWEEP SUMMARY: row=({c0.n},{c0.u}) {len(all_counts)} runs\n"
        f"{'='*60}",
    )
    print(
        f"{'B':>4} {'L':>6} {'low_entry':>10} {'floor':>8} {'stab':>6} "
        f"{'hse':>5} {'td1':>5} {'absrb':>7} {'ridge':>7} {'shld':>5}",
    )
    for c in all_counts:
        print(
            f"{c.B:>4} {c.L:>6} {c.low_entry_singleton_records:>10} "
            f"{c.floor_pass:>8} {c.stability_pass:>6} "
            f"{c.hse:>5} {c.terminal_deficit_1:>5} "
            f"{c.terminal_absorber:>7} {c.positive_ridge:>7} "
            f"{c.shield_no_ridge:>5}",
        )
    any_hse = any(c.hse > 0 for c in all_counts)
    any_shield = any(c.shield_no_ridge > 0 for c in all_counts)
    print(
        f"\n  HSE > 0: {any_hse}   shield+no-ridge > 0: {any_shield}",
    )
    min_nGs = [c.min_nG_A_minus for c in all_counts if c.min_nG_A_minus is not None]
    if min_nGs:
        overall_min = min(float(x) for x in min_nGs)
        print(f"  global min nG_A^- across sweep: {overall_min:.4f}")
    print()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


class _AppendRowAction(argparse.Action):
    """argparse action: accumulate --row n u pairs into a list of (n,u)."""

    def __call__(self, parser, namespace, values, option_string=None):
        if not hasattr(namespace, self.dest) or getattr(namespace, self.dest) is None:
            setattr(namespace, self.dest, [])
        getattr(namespace, self.dest).append(tuple(values))


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Survivor funnel sweep (IAP diagnostic)"
    )
    parser.add_argument(
        "--row",
        nargs=2,
        type=int,
        metavar=("N", "U"),
        action=_AppendRowAction,
        dest="rows",
        help="Row (n, u); may be repeated for multiple rows",
    )
    parser.add_argument("--floor-gate", type=float, default=DEFAULT_FLOOR_GATE)
    parser.add_argument("--centered-gate", type=float, default=DEFAULT_CENTERED_GATE)
    parser.add_argument(
        "--out-dir", type=Path, default=Path("working_data/survivor_ledgers")
    )
    parser.add_argument("--progress-every", type=int, default=500_000)
    parser.add_argument(
        "--b-center",
        type=int,
        default=None,
        help="Override B_center (default: auto from v_log2_centered policy)",
    )
    parser.add_argument(
        "--b-list",
        nargs="+",
        type=int,
        default=None,
        metavar="B",
        help="Override B sweep list explicitly",
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    rows_input: list[tuple[int, int]] = args.rows or []
    if not rows_input:
        print("[sweep] ERROR: provide at least one --row n u", file=sys.stderr)
        sys.exit(1)

    out_dir: Path = args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    for n_raw, u_raw in rows_input:
        row = Row(n=n_raw, u=u_raw)
        try:
            row.validate()
        except ValueError as exc:
            print(
                f"[sweep] SKIP row=({n_raw},{u_raw}): {exc}",
                file=sys.stderr,
            )
            continue

        all_counts = sweep_row(
            row,
            floor_gate=args.floor_gate,
            centered_gate=args.centered_gate,
            out_dir=out_dir,
            progress_every=args.progress_every,
            b_list=args.b_list,
            b_center=args.b_center,
        )

        sweep_path = out_dir / f"survivor_funnel_sweep_{n_raw}_{u_raw}.csv"
        write_sweep_csv(all_counts, sweep_path)
        print_sweep_summary(all_counts)


if __name__ == "__main__":
    main()
