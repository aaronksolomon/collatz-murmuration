"""Large-row surplus classifier for the L2-F27A lower scalar on-arc bound."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import math
from collections import Counter, defaultdict
from decimal import Decimal, getcontext
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_abc_layer2_reflected_two_arc_kernel import (
    in_forward_open_closed,
    interval_ones,
    prefix_ones,
    shifted_word,
)

DEFAULT_INPUTS = (
    "working_data/abc_layer2/word_perturbation_obstruction_lower_to_7205_h64_20260704_rows.csv,"
    "working_data/abc_layer2/word_perturbation_obstruction_cross_parent_1054_h64_20260704_rows.csv,"
    "working_data/abc_layer2/word_perturbation_obstruction_transition_dense_h64_20260706_rows.csv,"
    "working_data/abc_layer2/word_perturbation_obstruction_transition_intermediate_h64_20260706_rows.csv,"
    "working_data/abc_layer2/word_perturbation_obstruction_transition_boundary_h256_20260706_rows.csv,"
    "working_data/abc_layer2/word_perturbation_obstruction_multidefect_local_h64_20260706_rows.csv"
)
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/lower_scalar_surplus_large_20260706")
DEFAULT_MIN_N = 1577

getcontext().prec = 80
LOG2_3_DECIMAL = Decimal(3).ln() / Decimal(2).ln()


def read_rows(paths: tuple[Path, ...]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                row["source_file"] = path.name
                rows.append(row)
    return rows


def write_rows(path: Path, rows: list[dict[str, object]], *, fieldnames: list[str] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        names = fieldnames or (list(rows[0]) if rows else [])
        if not names:
            return
        writer = csv.DictWriter(handle, fieldnames=names)
        writer.writeheader()
        writer.writerows(rows)


def ceil_sigma_log2_3(sigma: int) -> int:
    return int((Decimal(sigma) * LOG2_3_DECIMAL).to_integral_value(rounding="ROUND_CEILING"))


def classify_rows(
    source_rows: list[dict[str, str]], *, min_n: int, progress_every: int
) -> tuple[list[dict[str, object]], Counter[str]]:
    words: dict[tuple[int, int], tuple[int, ...]] = {}
    output: list[dict[str, object]] = []
    skipped: Counter[str] = Counter()
    total = len(source_rows)
    for index, source in enumerate(source_rows, start=1):
        n = int(source["n"])
        u = int(source["u"])
        delta = int(source["Delta"])
        h = int(source["h"])
        p = int(source["p"])
        b = int(source["b"])
        s_h = int(source["rDelta"])

        if n < min_n:
            skipped["n_below_min"] += 1
            continue
        if p == s_h:
            skipped["seam_p_eq_s_h"] += 1
            continue
        if not in_forward_open_closed(start=2, stop=s_h, phase=p, n=n):
            skipped["p_off_forward_2_to_s"] += 1
            continue

        defect_word = words.setdefault((n, u), uniform_ab_parity_vector(n, u))
        defect_bits = shifted_word(defect_word, shift=b)
        defect_prefix = prefix_ones(defect_bits)

        arc_length = (p - s_h) % n
        arc_ones = interval_ones(defect_prefix, n=n, start=s_h, stop=p)
        sigma = arc_ones - delta
        log_gap = (arc_length * math.log(2)) - (sigma * math.log(3))
        rho_on = math.exp(-log_gap)
        ceil_bound = ""
        margin_int = ""
        if sigma > 0:
            ceil_bound_int = ceil_sigma_log2_3(sigma)
            ceil_bound = ceil_bound_int
            margin_int = arc_length - ceil_bound_int

        output.append(
            {
                "source_file": source["source_file"],
                "n": n,
                "u": u,
                "baseline_u": int(source["baseline_u"]),
                "parent_P": int(source["parent_P"]),
                "parent_Q": int(source["parent_Q"]),
                "Delta": delta,
                "h": h,
                "p": p,
                "s_h": s_h,
                "b": b,
                "arc_length_L_s_h_to_p": arc_length,
                "arc_ones_U_s_h_to_p": arc_ones,
                "sigma_U_minus_Delta": sigma,
                "rho_on": f"{rho_on:.17g}",
                "log_gap": f"{log_gap:.17g}",
                "ceil_bound": ceil_bound,
                "margin_int": margin_int,
                "placement_distance_2_to_p": (p - 2) % n,
                "placement_distance_2_to_s_h": (s_h - 2) % n,
                "complement_length_p_to_s_h": (s_h - p) % n,
                "segment_flip_signature": source.get("segment_flip_signature", ""),
                "segment_flip_count": source.get("segment_flip_count", ""),
                "segment_flip_positions": source.get("segment_flip_positions", ""),
            }
        )
        if progress_every > 0 and index % progress_every == 0:
            print(f"[progress] scanned={index}/{total} kept={len(output)} row=({n},{u}) h={h}", flush=True)
    output.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["Delta"]), int(row["h"])))
    return output, skipped


def min_by_delta(rows: list[dict[str, object]], key: str) -> dict[int, object]:
    values: dict[int, list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        values[int(row["Delta"])].append(row)
    result: dict[int, object] = {}
    for delta, items in values.items():
        if key == "margin_int":
            positive_items = [row for row in items if row[key] != ""]
            result[delta] = min((int(row[key]) for row in positive_items), default="")
        else:
            result[delta] = min(float(row[key]) for row in items)
    return dict(sorted(result.items()))


def summary_markdown(
    rows: list[dict[str, object]], skipped: Counter[str], *, prefix: Path, min_n: int
) -> str:
    sigma_nonpositive = sum(int(row["sigma_U_minus_Delta"]) <= 0 for row in rows)
    sigma_positive = len(rows) - sigma_nonpositive
    min_log_gap_row = min(rows, key=lambda row: float(row["log_gap"])) if rows else None
    max_rho_row = max(rows, key=lambda row: float(row["rho_on"])) if rows else None
    positive_rows = [row for row in rows if int(row["sigma_U_minus_Delta"]) > 0]
    min_margin = min((int(row["margin_int"]) for row in positive_rows), default="")
    by_delta = Counter(int(row["Delta"]) for row in rows)
    by_sigma = Counter(int(row["sigma_U_minus_Delta"]) for row in rows)

    lines = [
        "# Lower Scalar Large-Row Surplus Probe",
        "",
        f"Rows: [{prefix.name}_rows.csv]({prefix.name}_rows.csv)",
        f"Tight by log gap: [{prefix.name}_tight_log_gap.csv]({prefix.name}_tight_log_gap.csv)",
        f"Tight by rho: [{prefix.name}_tight_rho.csv]({prefix.name}_tight_rho.csv)",
        f"Tight positive surplus: [{prefix.name}_tight_margin.csv]({prefix.name}_tight_margin.csv)",
        f"Log: [{prefix.name}.log]({prefix.name}.log)",
        "",
        "## Filter",
        "",
        f"- `n >= {min_n}`",
        "- `p` on forward arc `2->s_h`",
        "- `p != s_h`",
        "- nonseam rows only",
        f"- skipped: `{dict(sorted(skipped.items()))}`",
        "",
        "## Summary",
        "",
        f"- rows: `{len(rows)}`",
        f"- `sigma <= 0`: `{sigma_nonpositive}`",
        f"- `sigma > 0`: `{sigma_positive}`",
        f"- min `log_gap`: `{float(min_log_gap_row['log_gap']) if min_log_gap_row else ''}`",
        f"- max `rho_on`: `{float(max_rho_row['rho_on']) if max_rho_row else ''}`",
        f"- min `margin_int` among `sigma > 0`: `{min_margin}`",
        f"- counts by `Delta`: `{dict(sorted(by_delta.items()))}`",
        f"- counts by `sigma`: `{dict(sorted(by_sigma.items()))}`",
        f"- min `margin_int` by `Delta`: `{min_by_delta(rows, 'margin_int')}`",
        f"- min `log_gap` by `Delta`: `{min_by_delta(rows, 'log_gap')}`",
        "",
        "## Interpretation",
        "",
    ]
    if sigma_positive == 0:
        lines.append(
            "Large-row placement forces `sigma <= 0` in this dataset, so the lower "
            "product bound reduces to the immediate surplus-free case."
        )
    else:
        lines.append(
            "Large-row placement does not force `sigma <= 0`; positive-surplus rows "
            "exist.  The next proof target is the denominator bound "
            "`L >= ceil((U-Delta) log_2 3)` for those rows."
        )
    if min_log_gap_row is not None:
        lines.extend(
            [
                "",
                "Tightest row:",
                "",
                f"- row: `({min_log_gap_row['n']},{min_log_gap_row['u']})`",
                f"- `Delta`: `{min_log_gap_row['Delta']}`",
                f"- `h`: `{min_log_gap_row['h']}`",
                f"- `sigma`: `{min_log_gap_row['sigma_U_minus_Delta']}`",
                f"- `L`: `{min_log_gap_row['arc_length_L_s_h_to_p']}`",
                f"- `U`: `{min_log_gap_row['arc_ones_U_s_h_to_p']}`",
                f"- `log_gap`: `{min_log_gap_row['log_gap']}`",
                f"- `rho_on`: `{min_log_gap_row['rho_on']}`",
            ]
        )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", default=DEFAULT_INPUTS)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    parser.add_argument("--min-n", type=int, default=DEFAULT_MIN_N)
    parser.add_argument("--progress-every", type=int, default=25)
    args = parser.parse_args()

    paths = tuple(Path(item) for item in args.inputs.split(",") if item)
    print(f"[start] inputs={len(paths)} min_n={args.min_n}", flush=True)
    source_rows = read_rows(paths)
    print(f"[source] rows={len(source_rows)}", flush=True)
    rows, skipped = classify_rows(source_rows, min_n=args.min_n, progress_every=args.progress_every)

    rows_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    tight_log_csv = args.output_prefix.parent / f"{args.output_prefix.name}_tight_log_gap.csv"
    tight_rho_csv = args.output_prefix.parent / f"{args.output_prefix.name}_tight_rho.csv"
    tight_margin_csv = args.output_prefix.parent / f"{args.output_prefix.name}_tight_margin.csv"
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"

    tight_log = sorted(rows, key=lambda row: float(row["log_gap"]))[:20]
    tight_rho = sorted(rows, key=lambda row: float(row["rho_on"]), reverse=True)[:20]
    tight_margin = sorted(
        [row for row in rows if row["margin_int"] != ""],
        key=lambda row: (int(row["margin_int"]), float(row["log_gap"])),
    )[:20]

    write_rows(rows_csv, rows)
    write_rows(tight_log_csv, tight_log, fieldnames=list(rows[0]) if rows else None)
    write_rows(tight_rho_csv, tight_rho, fieldnames=list(rows[0]) if rows else None)
    write_rows(tight_margin_csv, tight_margin, fieldnames=list(rows[0]) if rows else None)
    summary_md.write_text(summary_markdown(rows, skipped, prefix=args.output_prefix, min_n=args.min_n))

    print(f"[done] rows={rows_csv} count={len(rows)}", flush=True)
    print(f"[done] tight_log_gap={tight_log_csv}", flush=True)
    print(f"[done] tight_rho={tight_rho_csv}", flush=True)
    print(f"[done] tight_margin={tight_margin_csv}", flush=True)
    print(f"[done] summary={summary_md}", flush=True)


if __name__ == "__main__":
    main()
