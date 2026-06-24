"""Summarize L5 hidden-pressure branch buckets from ledger CSVs."""

from __future__ import annotations

import argparse
import csv
import math
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path


@dataclass(frozen=True)
class BucketRow:
    source_csv: str
    source: str
    role: str
    formal_hard: bool
    reset_type: str
    kappa_t: Fraction
    c_lambda: float | None
    parent_ridge: Fraction | None
    lower_side: bool
    hard_slab: bool
    target_window: bool
    collapse_boundary: bool
    noncollapsed: bool
    ridge_candidate: bool
    selector_scope: str
    return_class: str


def parse_fraction(value: str) -> Fraction | None:
    """Parse an optional fraction cell."""
    if value == "":
        return None
    return Fraction(value)


def parse_float(value: str) -> float | None:
    """Parse an optional float cell."""
    if value == "":
        return None
    return float(value)


def read_rows(
    paths: list[Path],
    *,
    kappa: Fraction,
    positive_width: Fraction,
    eta_ridge: Fraction,
    collapse_min: float,
    collapse_max: float,
    noncollapse_min: float,
) -> list[BucketRow]:
    """Read hidden-pressure rows and classify branch buckets."""
    rows: list[BucketRow] = []
    for path in paths:
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for raw in reader:
                kappa_t = parse_fraction(raw["kappa_t"])
                if kappa_t is None:
                    continue
                log_cell = parse_float(raw["reset_nlambda_over_k_log2"])
                c_lambda = None if log_cell is None else 2**log_cell
                parent_ridge = parse_fraction(raw["parent_ridge_over_mA"])
                reset_type = raw["reset_type"]
                lower_side = kappa_t > kappa
                hard_slab = -kappa <= kappa_t <= positive_width
                target_window = 0 < kappa_t <= kappa
                collapse_boundary = c_lambda is not None and collapse_min <= c_lambda <= collapse_max
                noncollapsed = c_lambda is not None and c_lambda >= noncollapse_min
                ridge_candidate = (
                    reset_type == "a1_w0"
                    and noncollapsed
                    and parent_ridge is not None
                    and parent_ridge >= eta_ridge
                )
                rows.append(
                    BucketRow(
                        source_csv=raw["source_csv"],
                        source=raw["source"],
                        role=raw["phase_role"],
                        formal_hard=raw["formal_hard"] == "1",
                        reset_type=reset_type,
                        kappa_t=kappa_t,
                        c_lambda=c_lambda,
                        parent_ridge=parent_ridge,
                        lower_side=lower_side,
                        hard_slab=hard_slab,
                        target_window=target_window,
                        collapse_boundary=collapse_boundary,
                        noncollapsed=noncollapsed,
                        ridge_candidate=ridge_candidate,
                        selector_scope=raw.get("selector_scope", "-") or "-",
                        return_class=raw.get("return_class", "-") or "-",
                    )
                )
    return rows


def fraction_float(value: Fraction | None) -> float | None:
    """Convert optional fraction to float."""
    if value is None:
        return None
    return float(value)


def profile(values: list[float | None]) -> str:
    """Return min/q50/q90/max profile."""
    finite = sorted(value for value in values if value is not None and math.isfinite(value))
    if not finite:
        return "-"
    q50 = finite[len(finite) // 2]
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return f"{finite[0]:.6g}/{q50:.6g}/{q90:.6g}/{finite[-1]:.6g}"


def compact(counter: Counter[str], *, top: int = 10) -> str:
    """Format a counter compactly."""
    if not counter:
        return "-"
    return ", ".join(f"`{key}`={value}" for key, value in counter.most_common(top))


def group_summary(name: str, rows: list[BucketRow]) -> str:
    """Return one markdown summary row."""
    reset_types = Counter(row.reset_type for row in rows)
    labels = Counter(f"{row.selector_scope}/{row.return_class}" for row in rows)
    return (
        f"| {name} | {len(rows)} | {sum(row.formal_hard for row in rows)} | "
        f"{compact(reset_types)} | "
        f"{sum(row.lower_side for row in rows)} | "
        f"{sum(row.hard_slab for row in rows)} | "
        f"{sum(row.target_window for row in rows)} | "
        f"{sum(row.collapse_boundary for row in rows)} | "
        f"{sum(row.noncollapsed for row in rows)} | "
        f"{sum(row.ridge_candidate for row in rows)} | "
        f"{profile([row.c_lambda for row in rows])} | "
        f"{profile([fraction_float(row.parent_ridge) for row in rows])} | "
        f"{compact(labels, top=6)} |"
    )


def write_markdown(rows: list[BucketRow], *, args: argparse.Namespace) -> str:
    """Build markdown report."""
    groups: list[tuple[str, list[BucketRow]]] = [
        ("all", rows),
        ("best_near_floor", [row for row in rows if row.role == "best_near_floor"]),
        ("active_index", [row for row in rows if row.role == "active_index"]),
        ("formal_hard", [row for row in rows if row.formal_hard]),
        ("positive_reset", [row for row in rows if row.reset_type == "a1_w0"]),
        ("reset_none", [row for row in rows if row.reset_type == "none"]),
        ("collapse_boundary", [row for row in rows if row.collapse_boundary]),
        ("ridge_candidates", [row for row in rows if row.ridge_candidate]),
    ]
    lines = [
        "# L5 Branch Bucket Audit",
        "",
        f"Lower-side threshold: `kappa_t > {args.kappa}`.",
        f"Hard slab: `-{args.kappa} <= kappa_t <= {args.positive_width}`.",
        f"Collapse boundary: `{args.collapse_min} <= nLambda/K <= {args.collapse_max}`.",
        f"Noncollapse: `nLambda/K >= {args.noncollapse_min}`.",
        f"Ridge candidate: positive reset, noncollapsed, parent ridge/mA >= `{args.eta_ridge}`.",
        "",
        "## Summary",
        "",
        "| group | records | hard | reset types | lower-side | hard slab | target window | "
        "collapse boundary | noncollapsed | ridge candidates | nLambda/K | parent ridge/mA | labels |",
        "|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|",
    ]
    lines.extend(group_summary(name, group) for name, group in groups)
    interesting = sorted(
        rows,
        key=lambda row: (
            not row.collapse_boundary,
            -float(row.kappa_t),
            -(row.c_lambda or -1),
        ),
    )[:30]
    lines.extend(
        [
            "",
            "## Boundary / Highest-Kappa Rows",
            "",
            "| source | role | hard | reset | kappa | nLambda/K | ridge/mA | lower | slab | labels |",
            "|---|---|---:|---|---:|---:|---:|---:|---:|---|",
        ]
    )
    for row in interesting:
        lines.append(
            "| "
            + " | ".join(
                [
                    f"`{row.source}`",
                    f"`{row.role}`",
                    "1" if row.formal_hard else "0",
                    f"`{row.reset_type}`",
                    f"{float(row.kappa_t):.6g}",
                    "" if row.c_lambda is None else f"{row.c_lambda:.6g}",
                    "" if row.parent_ridge is None else f"{float(row.parent_ridge):.6g}",
                    "1" if row.lower_side else "0",
                    "1" if row.hard_slab else "0",
                    f"`{row.selector_scope}/{row.return_class}`",
                ]
            )
            + " |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    """Run CLI."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--kappa", type=Fraction, default=Fraction(10, 1))
    parser.add_argument("--positive-width", type=Fraction, default=Fraction(10, 1))
    parser.add_argument("--eta-ridge", type=Fraction, default=Fraction(1, 1))
    parser.add_argument("--collapse-min", type=float, default=1.0)
    parser.add_argument("--collapse-max", type=float, default=8.0)
    parser.add_argument("--noncollapse-min", type=float, default=8.0)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    rows = read_rows(
        args.csv,
        kappa=args.kappa,
        positive_width=args.positive_width,
        eta_ridge=args.eta_ridge,
        collapse_min=args.collapse_min,
        collapse_max=args.collapse_max,
        noncollapse_min=args.noncollapse_min,
    )
    report = write_markdown(rows, args=args)
    if args.output is None:
        print(report)
    else:
        args.output.write_text(report)


if __name__ == "__main__":
    main()
