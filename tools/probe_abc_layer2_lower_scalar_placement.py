"""Classify the Layer 2 lower scalar sign by cyclic placement."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_abc_layer2_corrected_green_witness import fraction_text, parse_fraction_text
from tools.probe_abc_layer2_reflected_two_arc_kernel import (
    in_forward_open_closed,
    interval_product,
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
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/lower_scalar_placement_20260706")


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


def classify_rows(source_rows: list[dict[str, str]], *, progress_every: int) -> list[dict[str, object]]:
    words: dict[tuple[int, int], tuple[int, ...]] = {}
    rows: list[dict[str, object]] = []
    total = len(source_rows)
    for index, source in enumerate(source_rows, start=1):
        n = int(source["n"])
        u = int(source["u"])
        delta = int(source["Delta"])
        h = int(source["h"])
        p = int(source["p"])
        b = int(source["b"])
        s_h = int(source["rDelta"])

        defect_word = words.setdefault((n, u), uniform_ab_parity_vector(n, u))
        defect_bits = shifted_word(defect_word, shift=b)
        defect_prefix = prefix_ones(defect_bits)

        mu_delta = parse_fraction_text(source["mu_delta"])
        a_delta = Fraction(3 ** (u - delta), 1 << n)
        a_word = Fraction(3**u, 1 << n)
        r_2_to_p = interval_product(defect_prefix, n=n, start=2, stop=p)
        r_2_to_s = interval_product(defect_prefix, n=n, start=2, stop=s_h)
        r_p_to_s = interval_product(defect_prefix, n=n, start=p, stop=s_h)
        r_s_to_p = interval_product(defect_prefix, n=n, start=s_h, stop=p)
        q_h = r_2_to_s / r_2_to_p
        b_h = mu_delta * r_2_to_s
        epsilon = mu_delta - (1 / r_2_to_p)
        correction = epsilon * r_2_to_s
        p_on_forward = in_forward_open_closed(start=2, stop=s_h, phase=p, n=n)
        raw_arc_product = r_p_to_s * r_s_to_p
        seam_factor = a_word / raw_arc_product
        on_arc_symbolic_ratio = seam_factor * r_s_to_p / (3**delta)
        off_arc_symbolic_ratio = seam_factor * r_p_to_s * r_s_to_p * r_s_to_p / (3**delta)

        if p_on_forward:
            q_form = r_p_to_s
            exact_reduced_value = a_delta / r_p_to_s
            exact_reduced_target = "A_Delta/R_p_to_s<1"
            exact_reduced_pass = exact_reduced_value < 1
            ledger_reduced_value = r_s_to_p
            ledger_reduced_target = "R_s_to_p<1"
            ledger_reduced_pass = r_s_to_p < 1
        else:
            q_form = 1 / r_s_to_p
            exact_reduced_value = a_delta * r_s_to_p
            exact_reduced_target = "A_Delta*R_s_to_p<1"
            exact_reduced_pass = exact_reduced_value < 1
            ledger_reduced_value = exact_reduced_value
            ledger_reduced_target = exact_reduced_target
            ledger_reduced_pass = exact_reduced_pass

        off_arc_ledger_equiv_value = r_p_to_s * r_s_to_p * r_s_to_p
        row = {
            "source_file": source["source_file"],
            "n": n,
            "u": u,
            "baseline_u": int(source["baseline_u"]),
            "parent_P": int(source["parent_P"]),
            "parent_Q": int(source["parent_Q"]),
            "Delta": delta,
            "h": h,
            "p": p,
            "b": b,
            "s_h": s_h,
            "placement": "p_on_forward_2_to_s" if p_on_forward else "p_off_forward_2_to_s",
            "p_on_forward_arc_2_to_s": int(p_on_forward),
            "A_Delta": fraction_text(a_delta),
            "A_word": fraction_text(a_word),
            "B_h": fraction_text(b_h),
            "Q_h": fraction_text(q_h),
            "Q_form": fraction_text(q_form),
            "Q_form_residual": fraction_text(q_h - q_form),
            "epsilon": fraction_text(epsilon),
            "epsilon_R_2_to_s": fraction_text(correction),
            "R_2_to_p": fraction_text(r_2_to_p),
            "R_2_to_s": fraction_text(r_2_to_s),
            "R_p_to_s": fraction_text(r_p_to_s),
            "R_s_to_p": fraction_text(r_s_to_p),
            "raw_arc_product_R_p_s_R_s_p": fraction_text(raw_arc_product),
            "seam_factor_A_word_over_raw_arc_product": fraction_text(seam_factor),
            "seam_case_p_eq_s_h": int(p == s_h),
            "A_word_product_residual": fraction_text(a_word - raw_arc_product),
            "A_Delta_product_residual": fraction_text(a_delta - raw_arc_product),
            "A_Delta_lt_Q_h": int(a_delta < q_h),
            "A_Delta_lt_B_h": int(a_delta < b_h),
            "B_h_lt_1": int(b_h < 1),
            "lower_margin_Q_minus_A_Delta": fraction_text(q_h - a_delta),
            "lower_margin_B_h_minus_A_Delta": fraction_text(b_h - a_delta),
            "exact_reduced_target": exact_reduced_target,
            "exact_reduced_value": fraction_text(exact_reduced_value),
            "exact_reduced_margin_1_minus_value": fraction_text(1 - exact_reduced_value),
            "exact_reduced_pass": int(exact_reduced_pass),
            "on_arc_symbolic_ratio_seam_R_s_p_over_3_Delta": fraction_text(on_arc_symbolic_ratio),
            "off_arc_symbolic_ratio_seam_R_p_s_R_s_p_sq_over_3_Delta": fraction_text(
                off_arc_symbolic_ratio
            ),
            "active_symbolic_ratio_residual": fraction_text(
                exact_reduced_value
                - (on_arc_symbolic_ratio if p_on_forward else off_arc_symbolic_ratio)
            ),
            "ledger_reduced_target": ledger_reduced_target,
            "ledger_reduced_value": fraction_text(ledger_reduced_value),
            "ledger_reduced_margin_1_minus_value": fraction_text(1 - ledger_reduced_value),
            "ledger_reduced_pass": int(ledger_reduced_pass),
            "off_arc_ledger_equiv_R_p_s_R_s_p_sq": fraction_text(off_arc_ledger_equiv_value),
            "off_arc_ledger_equiv_pass": int(off_arc_ledger_equiv_value < 1),
            "R_s_to_p_lt_1": int(r_s_to_p < 1),
            "R_s_to_p_lt_3_to_Delta": int(r_s_to_p < 3**delta),
            "candidate_dependency": (
                "complementary_contraction_if_strengthened"
                if p_on_forward
                else "delta_scaled_complementary_product"
            ),
        }
        rows.append(row)
        if progress_every > 0 and index % progress_every == 0:
            print(f"[progress] {index}/{total} row=({n},{u}) Delta={delta} h={h}", flush=True)
    return rows


def smallest_margin_rows(
    rows: list[dict[str, object]], key: str, *, limit: int
) -> list[dict[str, object]]:
    return sorted(rows, key=lambda row: parse_fraction_text(str(row[key])))[:limit]


def summarize(rows: list[dict[str, object]], prefix: Path) -> str:
    total = len(rows)
    by_placement = Counter(str(row["placement"]) for row in rows)
    q_pass = Counter(
        (str(row["placement"]), int(row["A_Delta_lt_Q_h"])) for row in rows
    )
    exact_pass = Counter(
        (str(row["placement"]), int(row["exact_reduced_pass"])) for row in rows
    )
    ledger_pass = Counter(
        (str(row["placement"]), int(row["ledger_reduced_pass"])) for row in rows
    )
    lower_b_pass = sum(int(row["A_Delta_lt_B_h"]) for row in rows)
    q_form_zero = sum(parse_fraction_text(str(row["Q_form_residual"])) == 0 for row in rows)
    word_product_zero = sum(
        parse_fraction_text(str(row["A_word_product_residual"])) == 0 for row in rows
    )
    delta_product_zero = sum(
        parse_fraction_text(str(row["A_Delta_product_residual"])) == 0 for row in rows
    )
    seam_empty_arc = sum(int(row["p"]) == int(row["s_h"]) for row in rows)
    exact_failures = [row for row in rows if not int(row["exact_reduced_pass"])]
    q_failures = [row for row in rows if not int(row["A_Delta_lt_Q_h"])]
    ledger_failures = [row for row in rows if not int(row["ledger_reduced_pass"])]
    q_pass_text = dict(sorted((str(key), value) for key, value in q_pass.items()))
    exact_pass_text = dict(sorted((str(key), value) for key, value in exact_pass.items()))
    ledger_pass_text = dict(sorted((str(key), value) for key, value in ledger_pass.items()))

    by_parent = Counter(f"{row['parent_P']}/{row['parent_Q']}" for row in rows)
    by_delta = Counter(int(row["Delta"]) for row in rows)
    by_row: dict[tuple[int, int], int] = defaultdict(int)
    for row in rows:
        by_row[(int(row["n"]), int(row["u"]))] += 1

    tight_q = smallest_margin_rows(rows, "lower_margin_Q_minus_A_Delta", limit=8)
    tight_exact = smallest_margin_rows(rows, "exact_reduced_margin_1_minus_value", limit=8)

    lines = [
        "# Lower Scalar Cyclic Placement Probe",
        "",
        f"Rows: [{prefix.name}_rows.csv]({prefix.name}_rows.csv)",
        f"Tight rows: [{prefix.name}_tight_rows.csv]({prefix.name}_tight_rows.csv)",
        f"Failures: [{prefix.name}_failures.csv]({prefix.name}_failures.csv)",
        f"Log: [{prefix.name}.log]({prefix.name}.log)",
        "",
        "## Counts",
        "",
        f"- samples: `{total}`",
        f"- placements: `{dict(sorted(by_placement.items()))}`",
        f"- `A_Delta < Q_h`: `{sum(int(row['A_Delta_lt_Q_h']) for row in rows)}/{total}`",
        f"- `A_Delta < B_h`: `{lower_b_pass}/{total}`",
        f"- exact reduced inequality pass: `{sum(int(row['exact_reduced_pass']) for row in rows)}/{total}`",
        f"- ledger-requested reduced inequality pass: `{sum(int(row['ledger_reduced_pass']) for row in rows)}/{total}`",
        f"- `Q_h` placement factorization residual zero: `{q_form_zero}/{total}`",
        f"- `A_word = R_p_to_s R_s_to_p` residual zero: `{word_product_zero}/{total}`",
        f"- seam rows with `p=s_h` empty-arc convention: `{seam_empty_arc}`",
        f"- `A_Delta = R_p_to_s R_s_to_p` residual zero: `{delta_product_zero}/{total}`",
        f"- samples by parent: `{dict(sorted(by_parent.items()))}`",
        f"- samples by `Delta`: `{dict(sorted(by_delta.items()))}`",
        f"- samples by row: `{dict(sorted((str(key), value) for key, value in by_row.items()))}`",
        "",
        "## Placement Splits",
        "",
        f"- `A_Delta < Q_h` by placement/pass: `{q_pass_text}`",
        f"- exact reduced pass by placement/pass: `{exact_pass_text}`",
        f"- ledger reduced pass by placement/pass: `{ledger_pass_text}`",
        "",
        "## Failure Counts",
        "",
        f"- `A_Delta < Q_h` failures: `{len(q_failures)}`",
        f"- exact reduced failures: `{len(exact_failures)}`",
        f"- ledger-requested reduced failures: `{len(ledger_failures)}`",
        "",
        "## Tight Examples",
        "",
        "Smallest `Q_h - A_Delta` margins:",
    ]
    for row in tight_q:
        lines.append(
            f"- `({row['n']},{row['u']}) Delta={row['Delta']} h={row['h']} "
            f"{row['placement']} margin={row['lower_margin_Q_minus_A_Delta']}`"
        )
    lines.extend(["", "Smallest exact reduced margins:"])
    for row in tight_exact:
        lines.append(
            f"- `({row['n']},{row['u']}) Delta={row['Delta']} h={row['h']} "
            f"{row['exact_reduced_target']} margin={row['exact_reduced_margin_1_minus_value']}`"
        )
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "The sampled lower scalar sign is clean at the quotient level: "
            "`A_Delta < Q_h` holds for every row, and hence `A_Delta < B_h` "
            "also holds because the centered correction is positive.",
            "",
            "The placement factorization of `Q_h` is exact in all rows.  Away "
            "from seam rows with `p=s_h`, the product identity attached to the "
            "full defect word is `A_word = R_p_to_s R_s_to_p`; it is not "
            "`A_Delta = R_p_to_s R_s_to_p` when `Delta > 0`.  Therefore the "
            "on-arc exact reduction is `A_Delta/R_p_to_s < 1`, equivalently "
            "`R_s_to_p < 3^Delta` in nonseam rows, while the stronger "
            "ledger-requested condition `R_s_to_p < 1` should be treated as "
            "sufficient data, not the exact equivalence.",
            "",
            "Recommended L2-F27A route: prove `A_Delta < Q_h` by the two-case "
            "cyclic placement split.  Off-arc rows reduce directly to "
            "`A_Delta R_s_to_p < 1`; on-arc rows reduce to "
            "`A_Delta/R_p_to_s < 1`, or `R_s_to_p < 3^Delta` after substituting "
            "the full-word product identity.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", default=DEFAULT_INPUTS)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    parser.add_argument("--progress-every", type=int, default=25)
    args = parser.parse_args()

    paths = tuple(Path(item) for item in args.inputs.split(",") if item)
    print(f"[start] inputs={len(paths)}", flush=True)
    source_rows = read_rows(paths)
    print(f"[source] rows={len(source_rows)}", flush=True)
    rows = classify_rows(source_rows, progress_every=args.progress_every)
    rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["Delta"]), int(row["h"])))

    rows_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    tight_csv = args.output_prefix.parent / f"{args.output_prefix.name}_tight_rows.csv"
    failures_csv = args.output_prefix.parent / f"{args.output_prefix.name}_failures.csv"
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"

    failures = [
        row
        for row in rows
        if not int(row["A_Delta_lt_Q_h"]) or not int(row["exact_reduced_pass"])
    ]
    tight_rows = smallest_margin_rows(rows, "lower_margin_Q_minus_A_Delta", limit=40)

    write_rows(rows_csv, rows)
    write_rows(tight_csv, tight_rows, fieldnames=list(rows[0]) if rows else None)
    write_rows(failures_csv, failures, fieldnames=list(rows[0]) if rows else None)
    summary_md.write_text(summarize(rows, args.output_prefix))

    print(f"[done] rows={rows_csv}", flush=True)
    print(f"[done] tight={tight_csv}", flush=True)
    print(f"[done] failures={failures_csv} count={len(failures)}", flush=True)
    print(f"[done] summary={summary_md}", flush=True)


if __name__ == "__main__":
    main()
