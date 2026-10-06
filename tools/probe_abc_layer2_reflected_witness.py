"""Quick reflected near-minimum witness audit for ABC Layer 2 Section 26."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows, fraction_text, parse_fraction_text

DEFAULT_INPUT_CSV = Path("working_data/abc_layer2/word_perturbation_obstruction_lower_to_7205_h64_20260704_rows.csv")
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/reflected_near_minimum_witness_h64_20260704")


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def build_audit_rows(source_rows: list[dict[str, str]]) -> list[dict[str, object]]:
    audit_rows: list[dict[str, object]] = []
    for row in source_rows:
        n = int(row["n"])
        u = int(row["u"])
        baseline_u = int(row["baseline_u"])
        parent_p = int(row["parent_P"])
        parent_q = int(row["parent_Q"])
        delta = int(row["Delta"])
        h = int(row["h"])
        p = int(row["p"])
        b = int(row["b"])
        r0 = int(row["r0"])
        r_delta = int(row["rDelta"])
        sigma_argmax = int(row["sigma_argmax_phase"])

        switch_margin = parse_fraction_text(row["sigma_tropical"])
        sigma_delta = parse_fraction_text(row["sigma_direct"])

        audit_rows.append(
            {
                "n": n,
                "u": u,
                "baseline_u": baseline_u,
                "parent_P": parent_p,
                "parent_Q": parent_q,
                "Delta": delta,
                "p": p,
                "h": h,
                "b": b,
                "r0": r0,
                "rDelta": r_delta,
                "sigma_argmax": sigma_argmax,
                "kappa_from_rDelta": (r_delta - p + h) % n,
                "kappa_from_sigma_argmax": (sigma_argmax - p + h) % n,
                "rDelta_minus_r0_mod_n": (r_delta - r0) % n,
                "rDelta_minus_p_mod_n": (r_delta - p) % n,
                "rDelta_minus_b_mod_n": (r_delta - b) % n,
                "sigma_argmax_equals_rDelta": int(sigma_argmax == r_delta),
                "switch_margin_at_rDelta": fraction_text(switch_margin),
                "sigma_Delta": fraction_text(sigma_delta),
                "switch_margin_minus_sigma_Delta": fraction_text(switch_margin - sigma_delta),
                "switch_margin_equals_sigma_Delta": int(switch_margin == sigma_delta),
            }
        )
    audit_rows.sort(key=lambda item: (int(item["n"]), int(item["u"]), int(item["h"])))
    return audit_rows


def compact_values(values: list[int], *, limit: int = 12) -> str:
    unique = sorted(set(values))
    if len(unique) <= limit:
        return "[" + ",".join(str(value) for value in unique) + "]"
    head = ",".join(str(value) for value in unique[:limit])
    return f"[{head},...; count={len(unique)}]"


def modal_exceptions(items: list[dict[str, object]], field: str) -> tuple[int | None, list[int]]:
    counts = Counter(int(item[field]) for item in items)
    if not counts:
        return None, []
    modal_value = counts.most_common(1)[0][0]
    exceptions = [int(item["h"]) for item in items if int(item[field]) != modal_value]
    return modal_value, exceptions


def summary_markdown(rows: list[dict[str, object]], *, input_csv: Path, output_csv: Path) -> str:
    by_row: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        by_row[(int(row["n"]), int(row["u"]))].append(row)

    lines = [
        "# Reflected Near-Minimum Witness Audit",
        "",
        f"Input: [{input_csv.name}]({input_csv.name})",
        f"Rows: [{output_csv.name}]({output_csv.name})",
        "",
        "Hypothesis tested: `rDelta` / `sigma_argmax` follows `s_h = p + kappa - h mod n`.",
        "",
        "## Panel Summary",
        "",
    ]

    strong_survival_rows = 0
    weak_exception_rows = 0
    for (n, u), items in sorted(by_row.items()):
        items.sort(key=lambda item: int(item["h"]))
        kappa_r = [int(item["kappa_from_rDelta"]) for item in items]
        kappa_s = [int(item["kappa_from_sigma_argmax"]) for item in items]
        r_minus_r0 = [int(item["rDelta_minus_r0_mod_n"]) for item in items]
        r_minus_b = [int(item["rDelta_minus_b_mod_n"]) for item in items]
        r_minus_p = [int(item["rDelta_minus_p_mod_n"]) for item in items]
        modal_kappa, kappa_exceptions = modal_exceptions(items, "kappa_from_rDelta")
        sigma_all = all(int(item["sigma_argmax_equals_rDelta"]) for item in items)
        switch_all = all(int(item["switch_margin_equals_sigma_Delta"]) for item in items)
        kappa_r_constant = len(set(kappa_r)) == 1
        kappa_s_constant = len(set(kappa_s)) == 1
        finite_small = len(set(kappa_r)) <= 4
        sigma_hits = sum(int(item["sigma_argmax_equals_rDelta"]) for item in items)
        switch_hits = sum(int(item["switch_margin_equals_sigma_Delta"]) for item in items)
        if kappa_r_constant and sigma_all and switch_all:
            strong_survival_rows += 1
        elif finite_small and sigma_all and switch_all:
            weak_exception_rows += 1

        lines.extend(
            [
                f"- `({n},{u})`: samples `{len(items)}`, "
                f"`kappa_rDelta` values `{compact_values(kappa_r)}`, "
                f"`kappa_sigma` values `{compact_values(kappa_s)}`",
                f"  `kappa_rDelta` constant `{kappa_r_constant}`, "
                f"`kappa_sigma` constant `{kappa_s_constant}`, "
                f"small finite kappa set `{finite_small}`",
                f"  `sigma_argmax == rDelta` `{sigma_hits}/{len(items)}`, "
                f"`switch_margin == sigma_Delta` `{switch_hits}/{len(items)}`",
                f"  modal kappa `{modal_kappa}`, exception h values `{kappa_exceptions}`",
                f"  alternatives: `rDelta-r0` `{compact_values(r_minus_r0)}`, "
                f"`rDelta-b` `{compact_values(r_minus_b)}`, `rDelta-p` `{compact_values(r_minus_p)}`",
            ]
        )

    total_rows = len(by_row)
    lines.extend(
        [
            "",
            "## Falsification Read",
            "",
            f"- strong-survival rows: `{strong_survival_rows}/{total_rows}`",
            f"- weak finite-kappa rows: `{weak_exception_rows}/{total_rows}`",
            "- Strong survival requires constant `kappa_from_rDelta`, "
            "`sigma_argmax == rDelta`, and exact switch-margin equality throughout the sampled row.",
        ]
    )
    if strong_survival_rows == total_rows:
        lines.append("- Verdict: strong survival on this sampled panel.")
    elif strong_survival_rows >= 3:
        lines.append(
            "- Verdict: weak survival.  The reflected relation is clean on the larger rows "
            "but has lower-row exceptions."
        )
    else:
        lines.append(
            "- Verdict: falsified or not yet isolated on this sampled panel; inspect the row summaries above."
        )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-csv", type=Path, default=DEFAULT_INPUT_CSV)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = build_audit_rows(read_csv_rows(args.input_csv))
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(output_csv, rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows, input_csv=args.input_csv, output_csv=output_csv))
    print(f"rows_written={output_csv}")
    print(f"summary_written={output_md}")
    print(f"row_count={len(rows)}")


if __name__ == "__main__":
    main()
