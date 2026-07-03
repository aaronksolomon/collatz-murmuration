"""Targeted D.3 parent-cylinder probe for the ABC Layer 1 program.

This probe audits the determinant-one parent mechanism described in
`abc-layer1-work.md` Section D.3. It is intentionally cheap:

- it works from the existing convergent/semiconvergent catalog,
- computes the parent arithmetic directly,
- checks the predicted local gap cylinder from the AB support word,
- and prioritizes rows with the smallest cylinder margin `8u - 5n`.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import sys
import time
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_ab_sturmian_layer import local_gap_context_for_phase, support_gap_word

CATALOG_PATH = Path("data/convergents_log2_3.csv")
TARGET_CYLINDER = "2-2-1-2-1-2-1"
DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer1_d3/abc_layer1_d3_cylinder_20260701"


@dataclass(frozen=True)
class CatalogRow:
    row_type: str
    k: int
    j: int
    n: int
    u: int
    positive_d: bool
    ab_supported: bool
    notes: str


def load_catalog_rows() -> list[CatalogRow]:
    """Load the canonical log2(3) convergent/semiconvergent catalog."""
    rows: list[CatalogRow] = []
    with CATALOG_PATH.open(newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            n = int(row["n"])
            u = int(row["u"])
            rows.append(
                CatalogRow(
                    row_type=str(row["row_type"]),
                    k=int(row["k"]),
                    j=int(row["j"]),
                    n=n,
                    u=u,
                    positive_d=str(row["D_positive"]) == "True",
                    ab_supported=(n - u) <= u < 2 * (n - u),
                    notes=str(row["notes"]),
                )
            )
    return rows


def convergent_map(rows: list[CatalogRow]) -> dict[int, CatalogRow]:
    """Return the true convergent row at each CF level."""
    return {row.k: row for row in rows if row.row_type == "convergent"}


def infer_parent(row: CatalogRow, *, convergents: dict[int, CatalogRow]) -> tuple[int, int] | None:
    """Infer the D.3 parent convergent `P/Q` for one catalog row."""
    if row.row_type == "semiconvergent":
        parent = convergents.get(row.k)
    elif row.row_type == "convergent":
        parent = convergents.get(row.k - 1)
    else:
        parent = None
    if parent is None:
        return None
    return parent.n, parent.u


def row_filter(
    row: CatalogRow,
    *,
    min_n: int,
    max_n: int,
) -> bool:
    """Return whether one catalog row is in the cheap D.3 probe panel."""
    if row.n < min_n or row.n > max_n:
        return False
    if not row.positive_d or not row.ab_supported:
        return False
    slope = Fraction(row.n, row.u)
    return Fraction(3, 2) < slope < Fraction(8, 5)


def analyze_row(row: CatalogRow, *, parent: tuple[int, int]) -> dict[str, object]:
    """Compute the D.3 parent-cylinder certificate fields for one row."""
    p_parent, q_parent = parent
    n = row.n
    u = row.u
    determinant = q_parent * n - p_parent * u
    support_index = q_parent + 1
    support_point = (support_index * n) // u
    predicted_phase = p_parent + 2
    slope = Fraction(n, u)
    s = slope - 1
    theta_j = Fraction((support_index * n) % u, u)
    theta_formula = s + Fraction(determinant, u)
    cylinder_lower = s
    cylinder_upper = 3 - 4 * s
    cylinder_margin = 8 * u - 5 * n
    local_context = local_gap_context_for_phase(
        phase=predicted_phase,
        support=tuple((index * n) // u for index in range(u + 1)),
        support_gaps=support_gap_word(n, u),
    )
    exact_family_match = determinant == 1 and predicted_phase == support_point + 1
    return {
        "row_type": row.row_type,
        "k": row.k,
        "j": row.j,
        "n": n,
        "u": u,
        "notes": row.notes,
        "parent_P": p_parent,
        "parent_Q": q_parent,
        "determinant_Qn_minus_Pu": determinant,
        "determinant_one_flag": int(determinant == 1),
        "support_index_Q_plus_1": support_index,
        "support_point_qj": support_point,
        "expected_support_point_P_plus_1": p_parent + 1,
        "support_point_match_flag": int(support_point == p_parent + 1),
        "predicted_phase_P_plus_2": predicted_phase,
        "predicted_phase_equals_support_plus_1_flag": int(predicted_phase == support_point + 1),
        "slope_n_over_u": f"{float(slope):.12f}",
        "theta_j": f"{float(theta_j):.12f}",
        "theta_formula_s_plus_det_over_u": f"{float(theta_formula):.12f}",
        "theta_formula_match_flag": int(theta_j == theta_formula),
        "cylinder_lower_s": f"{float(cylinder_lower):.12f}",
        "cylinder_upper_3_minus_4s": f"{float(cylinder_upper):.12f}",
        "cylinder_margin_8u_minus_5n": cylinder_margin,
        "cylinder_margin_gt_1_flag": int(cylinder_margin > 1),
        "theta_in_cylinder_flag": int(cylinder_lower <= theta_j < cylinder_upper),
        "local_gap_context_at_predicted_phase": local_context,
        "target_cylinder_flag": int(local_context == TARGET_CYLINDER),
        "exact_family_match_flag": int(exact_family_match),
    }


def order_rows(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    """Prioritize the rows most likely to falsify the D.3 mechanism quickly."""
    return sorted(
        rows,
        key=lambda row: (
            abs(int(row["determinant_Qn_minus_Pu"]) - 1),
            abs(int(row["cylinder_margin_8u_minus_5n"])),
            int(row["n"]),
        ),
    )


def summarize_rows(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    """Return compact grouped D.3 summary counts."""
    determinant_hist = Counter(int(row["determinant_Qn_minus_Pu"]) for row in rows)
    return [
        {
            "row_count": len(rows),
            "determinant_one_count": sum(int(row["determinant_one_flag"]) for row in rows),
            "support_match_count": sum(int(row["support_point_match_flag"]) for row in rows),
            "phase_match_count": sum(
                int(row["predicted_phase_equals_support_plus_1_flag"]) for row in rows
            ),
            "theta_formula_match_count": sum(int(row["theta_formula_match_flag"]) for row in rows),
            "theta_in_cylinder_count": sum(int(row["theta_in_cylinder_flag"]) for row in rows),
            "target_cylinder_count": sum(int(row["target_cylinder_flag"]) for row in rows),
            "exact_family_match_count": sum(int(row["exact_family_match_flag"]) for row in rows),
            "determinant_hist": str(dict(sorted(determinant_hist.items()))),
        }
    ]


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    """Write one CSV output."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()) if rows else [])
        if rows:
            writer.writeheader()
            writer.writerows(rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-n", type=int, default=1)
    parser.add_argument("--max-n", type=int, default=20_000)
    parser.add_argument("--limit", type=int, default=12)
    parser.add_argument("--progress-every", type=int, default=5)
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    started = time.monotonic()
    rows = load_catalog_rows()
    convergents = convergent_map(rows)
    filtered = [row for row in rows if row_filter(row, min_n=args.min_n, max_n=args.max_n)]

    analyzed: list[dict[str, object]] = []
    for index, row in enumerate(filtered, start=1):
        parent = infer_parent(row, convergents=convergents)
        if parent is None:
            continue
        analyzed.append(analyze_row(row, parent=parent))
        if args.progress_every > 0 and index % args.progress_every == 0:
            elapsed = max(time.monotonic() - started, 1e-9)
            print(
                f"[abc-d3] scanned={index}/{len(filtered)} kept={len(analyzed)} "
                f"rate={index / elapsed:.2f}_rows_per_s",
                file=sys.stderr,
                flush=True,
            )

    ordered = order_rows(analyzed)
    limited = ordered[: args.limit] if args.limit > 0 else ordered
    summary = summarize_rows(limited)

    prefix = args.output_prefix
    rows_path = prefix.parent / f"{prefix.name}_rows.csv"
    summary_path = prefix.parent / f"{prefix.name}_summary.csv"
    write_csv(rows_path, limited)
    write_csv(summary_path, summary)

    print(f"rows_written={rows_path}")
    print(f"summary_written={summary_path}")
    print(f"rows_selected={len(limited)}")


if __name__ == "__main__":
    main()
