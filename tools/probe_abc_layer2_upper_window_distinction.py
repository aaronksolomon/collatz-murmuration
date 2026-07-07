"""Classify B_h < 1 failures versus reflected-anchor transport contraction."""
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
    "working_data/abc_layer2/word_perturbation_obstruction_cross_parent_1054_h64_20260704_rows.csv"
)
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/upper_window_distinction_20260706")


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
        if not rows and fieldnames is None:
            return
        writer = csv.DictWriter(handle, fieldnames=fieldnames or list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def sign_text(value: Fraction) -> str:
    if value > 0:
        return "+"
    if value < 0:
        return "-"
    return "0"


def classify_rows(source_rows: list[dict[str, str]]) -> list[dict[str, object]]:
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
        p_on_forward_arc_2_to_s = in_forward_open_closed(start=2, stop=s_h, phase=p, n=n)

        epsilon = mu_delta - (1 / r_2_to_p)
        cyclic_factor = Fraction(1) if p_on_forward_arc_2_to_s else 1 / a_word
        leading_term = cyclic_factor * r_p_to_s
        correction = epsilon * r_2_to_s
        b_h = mu_delta * r_2_to_s
        b_h_factored = leading_term + correction
        anchor_margin = 1 - r_p_to_s
        cyclic_margin = 1 - leading_term
        upper_margin = 1 - b_h
        lower_margin = b_h - a_delta
        complementary_margin = 1 - r_s_to_p
        word_product_lower_margin = a_word - a_delta
        factorization_residual = b_h - b_h_factored
        word_product_residual = a_word - (r_p_to_s * r_s_to_p)

        if b_h < 1:
            upper_class = "upper_window_ok"
        elif leading_term >= 1:
            upper_class = "cyclic_leading_term_ge_1"
        elif correction >= cyclic_margin:
            upper_class = "centered_correction_exceeds_cyclic_margin"
        else:
            upper_class = "unclassified_upper_failure"

        if a_delta < b_h:
            lower_class = "lower_sign_ok"
        elif r_s_to_p < 1:
            lower_class = "unexpected_lower_failure_despite_complement"
        else:
            lower_class = "complementary_contraction_failure"

        rows.append(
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
                "b": b,
                "s_h": s_h,
                "kappa": (s_h - p + h) % n,
                "A_Delta": fraction_text(a_delta),
                "A_word": fraction_text(a_word),
                "B_h": fraction_text(b_h),
                "R_2_to_p": fraction_text(r_2_to_p),
                "R_2_to_s": fraction_text(r_2_to_s),
                "R_p_to_s": fraction_text(r_p_to_s),
                "R_s_to_p": fraction_text(r_s_to_p),
                "p_on_forward_arc_2_to_s": int(p_on_forward_arc_2_to_s),
                "cyclic_factor": fraction_text(cyclic_factor),
                "cyclic_leading_term": fraction_text(leading_term),
                "epsilon": fraction_text(epsilon),
                "epsilon_sign": sign_text(epsilon),
                "epsilon_R_2_to_s": fraction_text(correction),
                "anchor_margin_1_minus_R_p_to_s": fraction_text(anchor_margin),
                "cyclic_margin_1_minus_leading_term": fraction_text(cyclic_margin),
                "upper_margin_1_minus_B_h": fraction_text(upper_margin),
                "lower_margin_B_h_minus_A_Delta": fraction_text(lower_margin),
                "complementary_margin_1_minus_R_s_to_p": fraction_text(complementary_margin),
                "word_product_lower_margin_A_word_minus_A_Delta": fraction_text(word_product_lower_margin),
                "B_h_lt_1": int(b_h < 1),
                "A_Delta_lt_B_h": int(a_delta < b_h),
                "R_p_to_s_lt_1": int(r_p_to_s < 1),
                "R_s_to_p_lt_1": int(r_s_to_p < 1),
                "cyclic_leading_term_lt_1": int(leading_term < 1),
                "correction_ge_cyclic_margin": int(correction >= cyclic_margin),
                "B_h_factorization_residual": fraction_text(factorization_residual),
                "A_word_product_residual": fraction_text(word_product_residual),
                "upper_failure_class": upper_class,
                "lower_failure_class": lower_class,
            }
        )
        if index % 10 == 0:
            print(f"[progress] {index}/{total} row=({n},{u}) h={h}", flush=True)
    return rows


def summary(rows: list[dict[str, object]], prefix: Path) -> str:
    total = len(rows)
    upper_failures = [row for row in rows if not int(row["B_h_lt_1"])]
    lower_failures = [row for row in rows if not int(row["A_Delta_lt_B_h"])]
    upper_class = Counter(str(row["upper_failure_class"]) for row in rows)
    upper_fail_class = Counter(str(row["upper_failure_class"]) for row in upper_failures)
    lower_class = Counter(str(row["lower_failure_class"]) for row in rows)
    by_parent = Counter(f"{row['parent_P']}/{row['parent_Q']}" for row in upper_failures)
    by_row: dict[tuple[int, int], int] = defaultdict(int)
    by_h = Counter(int(row["h"]) for row in upper_failures)
    for row in upper_failures:
        by_row[(int(row["n"]), int(row["u"]))] += 1
    factorization_zero = sum(
        parse_fraction_text(str(row["B_h_factorization_residual"])) == 0 for row in rows
    )
    product_zero = sum(parse_fraction_text(str(row["A_word_product_residual"])) == 0 for row in rows)
    upper_fail_arc = Counter(str(row["p_on_forward_arc_2_to_s"]) for row in upper_failures)
    lines = [
        "# Upper Window Distinction Classifier",
        "",
        f"Rows: [{prefix.name}_rows.csv]({prefix.name}_rows.csv)",
        f"Upper failures: [{prefix.name}_upper_failures.csv]({prefix.name}_upper_failures.csv)",
        f"Summary: [{prefix.name}_summary.md]({prefix.name}_summary.md)",
        f"Log: [{prefix.name}.log]({prefix.name}.log)",
        "",
        f"- samples: `{total}`",
        f"- `A_Delta < B_h`: `{total - len(lower_failures)}/{total}`",
        f"- `B_h < 1`: `{total - len(upper_failures)}/{total}`",
        f"- lower failures: `{len(lower_failures)}`",
        f"- upper failures: `{len(upper_failures)}`",
        f"- cyclic `B_h` factorization residual zero: `{factorization_zero}/{total}`",
        f"- `A_word = R_p_to_s R_s_to_p` residual zero: `{product_zero}/{total}`",
        f"- upper classes: `{dict(sorted(upper_class.items()))}`",
        f"- upper failure classes: `{dict(sorted(upper_fail_class.items()))}`",
        f"- lower classes: `{dict(sorted(lower_class.items()))}`",
        f"- upper failure `p` on forward arc `2->s_h`: `{dict(sorted(upper_fail_arc.items()))}`",
        f"- upper failures by parent: `{dict(sorted(by_parent.items()))}`",
        f"- upper failures by row: `{dict(sorted((str(key), value) for key, value in by_row.items()))}`",
        f"- upper failure h values: `{dict(sorted(by_h.items()))}`",
        "",
        "Interpretation: the lower sign `A_Delta < B_h` has no sampled failures. "
        "The panel-level upper failures are also not raw failures of "
        "`R_p_to_s < 1`; they occur when the cyclic leading term for `B_h` is "
        "already at least one. In every sampled upper failure, `p` is not on the "
        "forward arc `2->s_h`, so the leading term is `R_p_to_s/A_word`, not "
        "`R_p_to_s`.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", default=DEFAULT_INPUTS)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    args = parser.parse_args()
    paths = tuple(Path(item) for item in args.inputs.split(",") if item)
    print(f"[start] inputs={len(paths)}", flush=True)
    source_rows = read_rows(paths)
    print(f"[source] rows={len(source_rows)}", flush=True)
    rows = classify_rows(source_rows)
    rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"])))
    upper_failures = [row for row in rows if not int(row["B_h_lt_1"])]
    rows_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    failures_csv = args.output_prefix.parent / f"{args.output_prefix.name}_upper_failures.csv"
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    write_rows(rows_csv, rows)
    write_rows(failures_csv, upper_failures, fieldnames=list(rows[0]) if rows else None)
    summary_md.write_text(summary(rows, args.output_prefix))
    print(f"[done] rows={rows_csv}", flush=True)
    print(f"[done] upper_failures={failures_csv} count={len(upper_failures)}", flush=True)
    print(f"[done] summary={summary_md}", flush=True)


if __name__ == "__main__":
    main()
