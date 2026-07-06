"""Check the L2-R28 active lower-approximant selection rule."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import math
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer2_l2r28_cut_diagnostic import (
    LAMBDA_STAR,
    compact_ints,
    continued_fraction,
    continued_fraction_float,
    convergent_denominators,
    length_classification,
    semiconvergent_denominators,
)

DEFAULT_INPUT = Path("working_data/abc_layer2/l2r28_theorem_checklist_intermediate_h0_20260706_rows.csv")
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/l2r28_lemma_a_check_intermediate_h0_20260706")
TOL = 1e-12


@dataclass(frozen=True)
class Pair:
    length: int
    count: int

    @property
    def ratio(self) -> float:
        return self.count / self.length

    @property
    def delta(self) -> float:
        return LAMBDA_STAR * self.length - self.count

    def text(self) -> str:
        return f"{self.length}:{self.count}"


def lower_record_pairs(max_length: int) -> list[Pair]:
    records: list[Pair] = []
    best_delta = math.inf
    for length in range(1, max_length + 1):
        count = math.floor(LAMBDA_STAR * length)
        if count <= 0:
            continue
        pair = Pair(length, count)
        if pair.delta > TOL and pair.delta < best_delta - TOL:
            records.append(pair)
            best_delta = pair.delta
    return records


def brute_alpha_minimizer(alpha: Fraction, max_length: int) -> Pair:
    best: Pair | None = None
    for length in range(1, max_length + 1):
        count = (alpha.numerator * length) // alpha.denominator
        pair = Pair(length, count)
        if pair.count <= 0 or pair.delta <= TOL:
            continue
        if best is None or pair.delta < best.delta - TOL or (
            abs(pair.delta - best.delta) <= TOL and pair.length < best.length
        ):
            best = pair
    if best is None:
        raise ValueError(f"no candidate for alpha={alpha} max_length={max_length}")
    return best


def active_lower_record(alpha: Fraction, records: list[Pair], max_length: int) -> tuple[Pair | None, Pair | None]:
    admissible = [
        pair
        for pair in records
        if pair.length <= max_length and pair.count * alpha.denominator <= alpha.numerator * pair.length
    ]
    next_pairs = [
        pair for pair in records if pair.count * alpha.denominator > alpha.numerator * pair.length
    ]
    active = min(admissible, key=lambda pair: (pair.delta, pair.length)) if admissible else None
    successor = min(next_pairs, key=lambda pair: (pair.ratio, pair.length)) if next_pairs else None
    return active, successor


def lower_neighbor(alpha: Fraction, records: list[Pair]) -> Pair | None:
    admissible = [
        pair for pair in records if pair.count * alpha.denominator <= alpha.numerator * pair.length
    ]
    return max(admissible, key=lambda pair: (pair.ratio, -pair.length)) if admissible else None


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("")
        return
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def pair_class_fields(pair: Pair, alpha: Fraction) -> dict[str, object]:
    slope_cf = continued_fraction(alpha)
    slope_denoms = convergent_denominators(slope_cf)
    slope_semis = semiconvergent_denominators(slope_cf)
    lambda_cf = continued_fraction_float(LAMBDA_STAR)
    lambda_denoms = convergent_denominators(lambda_cf)
    lambda_semis = semiconvergent_denominators(lambda_cf)
    return {
        "slope_cf_terms": compact_ints(slope_cf, limit=20),
        "slope_cf_denominators": compact_ints(slope_denoms, limit=20),
        "lambda_cf_terms": compact_ints(lambda_cf, limit=20),
        "lambda_cf_denominators": compact_ints(lambda_denoms, limit=20),
        "active_slope_cf_class": length_classification([pair.length], slope_denoms, slope_semis),
        "active_lambda_cf_class": length_classification([pair.length], lambda_denoms, lambda_semis),
    }


def analyze_rows(input_csv: Path) -> list[dict[str, object]]:
    source_rows = list(csv.DictReader(input_csv.open()))
    max_length = max(int(row["m"]) - 1 for row in source_rows)
    records = lower_record_pairs(max(10000, 20 * max_length))
    output: list[dict[str, object]] = []
    for row in source_rows:
        m = int(row["m"])
        ones = int(row["ones"])
        alpha = Fraction(ones, m)
        active = Pair(int(row["critical_L"]), int(row["critical_p"]))
        brute = brute_alpha_minimizer(alpha, m - 1)
        record_active, next_not_admissible = active_lower_record(alpha, records, m - 1)
        lower = lower_neighbor(alpha, records)
        classes = pair_class_fields(active, alpha)
        output.append(
            {
                "n": row["n"],
                "u_delta": row["u_delta"],
                "m": m,
                "ones": ones,
                "alpha": f"{float(alpha):.17g}",
                "critical_pair": active.text(),
                "critical_delta": f"{active.delta:.17g}",
                "floor_alpha_critical_L": (ones * active.length) // m,
                "floor_alpha_equals_critical_p": int((ones * active.length) // m == active.count),
                "brute_alpha_min_pair": brute.text(),
                "brute_alpha_min_delta": f"{brute.delta:.17g}",
                "critical_matches_brute_alpha_min": int(active == brute),
                "lower_record_active_pair": "" if record_active is None else record_active.text(),
                "lower_record_active_delta": "" if record_active is None else f"{record_active.delta:.17g}",
                "critical_matches_lower_record_active": int(active == record_active),
                "predecessor_lower_approximant": "" if lower is None else lower.text(),
                "predecessor_gap_alpha_minus_ratio": "" if lower is None else f"{float(alpha) - lower.ratio:.17g}",
                "next_not_admissible_lower_approximant": ""
                if next_not_admissible is None
                else next_not_admissible.text(),
                "gap_to_next_not_admissible": ""
                if next_not_admissible is None
                else f"{next_not_admissible.ratio - float(alpha):.17g}",
                "lambda_lower_record_index": next(
                    (index for index, pair in enumerate(records) if pair == active),
                    "",
                ),
                "lambda_lower_record_generation": "lambda_lower_record"
                if any(pair == active for pair in records)
                else "not_lambda_lower_record",
                **classes,
            }
        )
    return output


def summary_markdown(rows: list[dict[str, object]], *, output_prefix: Path) -> str:
    return "\n".join(
        [
            "# L2-R28 Lemma A Check",
            "",
            f"Rows: [{output_prefix.name}_rows.csv]({output_prefix.name}_rows.csv)",
            "",
            f"- samples: `{len(rows)}`",
            "- critical matches brute alpha-minimizer: "
            f"`{sum(int(row['critical_matches_brute_alpha_min']) for row in rows)}/{len(rows)}`",
            "- critical matches lambda lower-record active pair: "
            f"`{sum(int(row['critical_matches_lower_record_active']) for row in rows)}/{len(rows)}`",
            "- floor(alpha * critical_L) equals critical_p: "
            f"`{sum(int(row['floor_alpha_equals_critical_p']) for row in rows)}/{len(rows)}`",
            "",
            "| row | alpha | critical | brute min | next not admissible | next gap | classes |",
            "|---|---:|---|---|---|---:|---|",
            *[
                f"| `({row['n']},{row['u_delta']})` | {row['alpha']} | "
                f"{row['critical_pair']} | {row['brute_alpha_min_pair']} | "
                f"{row['next_not_admissible_lower_approximant']} | {row['gap_to_next_not_admissible']} | "
                f"{row['active_lambda_cf_class']} / {row['active_slope_cf_class']} |"
                for row in rows
            ],
            "",
        ]
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-csv", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = analyze_rows(args.input_csv)
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    write_csv(output_csv, rows)
    output_md.write_text(summary_markdown(rows, output_prefix=args.output_prefix))
    print(f"rows_written={output_csv}", flush=True)
    print(f"summary_written={output_md}", flush=True)


if __name__ == "__main__":
    main()
