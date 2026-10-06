"""Sweep simple reflected two-arc flip-weight conventions for Section 27."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Callable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows, parse_fraction_text
from tools.probe_abc_layer2_reflected_two_arc_kernel import (
    StreamingCsvWriter,
    in_forward_open_closed,
    interval_ones,
    interval_product,
    prefix_ones,
    read_csv_rows,
    shifted_word,
)

DEFAULT_INPUT_CSV = Path("working_data/abc_layer2/word_perturbation_obstruction_lower_to_7205_h64_20260704_rows.csv")
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/two_arc_weight_variant_sweep_h64_20260704")


@dataclass(frozen=True)
class WeightVariant:
    prefix_source: str
    index_shift: int
    exponent_side: str
    arc_phase_shift: int
    sign_mode: str
    odd_weight: str

    @property
    def name(self) -> str:
        return (
            f"{self.prefix_source}_idx{self.index_shift}_{self.exponent_side}_"
            f"arc{self.arc_phase_shift}_{self.sign_mode}_{self.odd_weight}"
        )


def weight_variants() -> tuple[WeightVariant, ...]:
    variants: list[WeightVariant] = []
    for prefix_source in ("baseline", "defect"):
        for index_shift in (0, 1):
            for exponent_side in ("suffix", "prefix"):
                for arc_phase_shift in (0, 1):
                    for sign_mode in ("new_minus_old", "old_minus_new"):
                        for odd_weight in ("none", "divide_by_3", "multiply_by_3"):
                            variants.append(
                                WeightVariant(
                                    prefix_source=prefix_source,
                                    index_shift=index_shift,
                                    exponent_side=exponent_side,
                                    arc_phase_shift=arc_phase_shift,
                                    sign_mode=sign_mode,
                                    odd_weight=odd_weight,
                                )
                            )
    return tuple(variants)


@lru_cache(maxsize=None)
def pow3(exp: int) -> int:
    return 3**exp


def local_weight(
    *,
    prefix: tuple[int, ...],
    bits: tuple[int, ...],
    variant: WeightVariant,
    n: int,
    flip_index: int,
) -> Fraction:
    shifted_index = (flip_index + variant.index_shift) % n
    if variant.exponent_side == "suffix":
        ones = interval_ones(prefix, n=n, start=(shifted_index + 1) % n, stop=shifted_index)
    else:
        ones = interval_ones(prefix, n=n, start=shifted_index, stop=(shifted_index + 1) % n)
    weight = Fraction((1 << shifted_index) * pow3(ones), 1)
    bit_for_odd_weight = bits[shifted_index]
    if variant.odd_weight == "divide_by_3" and bit_for_odd_weight:
        weight /= 3
    elif variant.odd_weight == "multiply_by_3" and bit_for_odd_weight:
        weight *= 3
    return weight


def build_variant_rows(  # noqa: C901
    source_rows: list[dict[str, str]],
    *,
    variants: tuple[WeightVariant, ...],
    progress_every: int = 0,
    row_callback: Callable[[dict[str, object]], None] | None = None,
) -> list[dict[str, object]]:
    words: dict[tuple[int, int], tuple[int, ...]] = {}
    score: dict[str, dict[str, object]] = {
        variant.name: {
            "variant": variant,
            "samples": 0,
            "exact_residual_zero": 0,
            "sign_match": 0,
            "closure_sign_match": 0,
            "nonzero_source": 0,
            "ratios": defaultdict(set),
            "residual_signs": set(),
        }
        for variant in variants
    }
    total = len(source_rows)
    for sample_index, source in enumerate(source_rows, start=1):
        n = int(source["n"])
        u = int(source["u"])
        baseline_u = int(source["baseline_u"])
        delta = int(source["Delta"])
        b = int(source["b"])
        s_h = int(source["rDelta"])
        baseline_word = words.setdefault((n, baseline_u), uniform_ab_parity_vector(n, baseline_u))
        defect_word = words.setdefault((n, u), uniform_ab_parity_vector(n, u))
        baseline_bits = shifted_word(baseline_word, shift=b)
        defect_bits = shifted_word(defect_word, shift=b)
        prefixes = {
            "baseline": prefix_ones(baseline_bits),
            "defect": prefix_ones(defect_bits),
        }

        mu_delta = parse_fraction_text(source["mu_delta"])
        green_profile = parse_fraction_text(source["green_profile"])
        mu_sigma = parse_fraction_text(source["mu_sigma"])
        transport_drift = parse_fraction_text(source["transport_drift"])
        psi_0 = parse_fraction_text(source["Psi_0"])
        c_total = parse_fraction_text(source["C_total"])
        a_delta = Fraction(3 ** (u - delta), 1 << n)
        r_2_to_s = interval_product(prefixes["defect"], n=n, start=2, stop=s_h)
        b_h = mu_delta * r_2_to_s
        c_i = 1 - b_h
        c_ii = a_delta / r_2_to_s - mu_delta
        source_aligned_mass = (1 - a_delta) * (green_profile + mu_sigma)
        closure_rhs_net = (1 - a_delta) * (psi_0 - transport_drift)
        source_closure_margin = (1 - a_delta) * (c_total - psi_0)

        masses = {variant.name: [Fraction(0, 1), Fraction(0, 1)] for variant in variants}
        for flip_index, (old_bit, new_bit) in enumerate(zip(baseline_bits, defect_bits, strict=True)):
            if old_bit == new_bit:
                continue
            base_sign = new_bit - old_bit
            arc_by_shift = {
                arc_phase_shift: int(
                    in_forward_open_closed(
                        start=2,
                        stop=s_h,
                        phase=(flip_index + arc_phase_shift) % n,
                        n=n,
                    )
                )
                for arc_phase_shift in (0, 1)
            }
            for prefix_source in ("baseline", "defect"):
                prefix = prefixes[prefix_source]
                bits = baseline_bits if prefix_source == "baseline" else defect_bits
                for index_shift in (0, 1):
                    shifted_index = (flip_index + index_shift) % n
                    for exponent_side in ("suffix", "prefix"):
                        if exponent_side == "suffix":
                            ones = interval_ones(
                                prefix,
                                n=n,
                                start=(shifted_index + 1) % n,
                                stop=shifted_index,
                            )
                        else:
                            ones = interval_ones(
                                prefix,
                                n=n,
                                start=shifted_index,
                                stop=(shifted_index + 1) % n,
                            )
                        base_weight = Fraction((1 << shifted_index) * pow3(ones), 1)
                        for odd_weight in ("none", "divide_by_3", "multiply_by_3"):
                            weight = base_weight
                            if odd_weight == "divide_by_3" and bits[shifted_index]:
                                weight = base_weight / 3
                            elif odd_weight == "multiply_by_3" and bits[shifted_index]:
                                weight = base_weight * 3
                            for arc_phase_shift, arc_i_flag in arc_by_shift.items():
                                for sign_mode in ("new_minus_old", "old_minus_new"):
                                    sign = base_sign if sign_mode == "new_minus_old" else -base_sign
                                    variant_name = (
                                        f"{prefix_source}_idx{index_shift}_{exponent_side}_"
                                        f"arc{arc_phase_shift}_{sign_mode}_{odd_weight}"
                                    )
                                    masses[variant_name][0 if arc_i_flag else 1] += sign * weight

        for variant in variants:
            mass_i, mass_ii = masses[variant.name]

            aligned_mass = c_i * mass_i + c_ii * mass_ii
            residual = aligned_mass - source_aligned_mass
            closure_margin = aligned_mass - closure_rhs_net
            item = score[variant.name]
            item["samples"] = int(item["samples"]) + 1
            item["exact_residual_zero"] = int(item["exact_residual_zero"]) + int(residual == 0)
            item["sign_match"] = int(item["sign_match"]) + int((aligned_mass > 0) == (source_aligned_mass > 0))
            item["closure_sign_match"] = int(item["closure_sign_match"]) + int(
                (closure_margin > 0) == (source_closure_margin > 0)
            )
            item["residual_signs"].add(0 if residual == 0 else (1 if residual > 0 else -1))
            if source_aligned_mass != 0:
                item["nonzero_source"] = int(item["nonzero_source"]) + 1
                item["ratios"][(n, u)].add(aligned_mass / source_aligned_mass)

        if progress_every > 0 and sample_index % progress_every == 0:
            print(f"progress samples={sample_index}/{total} row={n}:{u} h={source['h']}", flush=True)

    rows: list[dict[str, object]] = []
    for variant_name, item in score.items():
        ratios_by_row: defaultdict[tuple[int, int], set[Fraction]] = item["ratios"]
        row_ratio_counts = {key: len(values) for key, values in ratios_by_row.items()}
        constant_ratio_rows = sum(count == 1 for count in row_ratio_counts.values())
        max_ratio_count = max(row_ratio_counts.values(), default=0)
        variant = item["variant"]
        row = {
            "variant": variant_name,
            "prefix_source": variant.prefix_source,
            "index_shift": variant.index_shift,
            "exponent_side": variant.exponent_side,
            "arc_phase_shift": variant.arc_phase_shift,
            "sign_mode": variant.sign_mode,
            "odd_weight": variant.odd_weight,
            "samples": item["samples"],
            "exact_residual_zero": item["exact_residual_zero"],
            "sign_match": item["sign_match"],
            "closure_sign_match": item["closure_sign_match"],
            "constant_ratio_rows": constant_ratio_rows,
            "max_ratio_count_by_row": max_ratio_count,
            "residual_signs": ",".join(str(value) for value in sorted(item["residual_signs"])),
        }
        rows.append(row)
        if row_callback is not None:
            row_callback(row)
    rows.sort(
        key=lambda row: (
            -int(row["exact_residual_zero"]),
            -int(row["constant_ratio_rows"]),
            int(row["max_ratio_count_by_row"]),
            -int(row["closure_sign_match"]),
            -int(row["sign_match"]),
            str(row["variant"]),
        )
    )
    return rows


def summary_markdown(rows: list[dict[str, object]], *, input_csv: Path, output_csv: Path) -> str:
    top = rows[:12]
    exact = [row for row in rows if int(row["exact_residual_zero"]) == int(row["samples"])]
    constant = [row for row in rows if int(row["constant_ratio_rows"]) == 5]
    lines = [
        "# Two-Arc Weight Variant Sweep",
        "",
        f"Input: [{input_csv.name}]({input_csv.name})",
        f"Rows: [{output_csv.name}]({output_csv.name})",
        "",
        f"- variants tested: `{len(rows)}`",
        f"- exact variants: `{len(exact)}`",
        f"- constant-ratio-by-row variants: `{len(constant)}`",
        "",
        "## Top Ranked Variants",
        "",
    ]
    for row in top:
        lines.append(
            "- "
            f"`{row['variant']}`: exact `{row['exact_residual_zero']}/{row['samples']}`, "
            f"constant-ratio rows `{row['constant_ratio_rows']}/5`, "
            f"max ratio count `{row['max_ratio_count_by_row']}`, "
            f"closure sign `{row['closure_sign_match']}/{row['samples']}`, "
            f"sign `{row['sign_match']}/{row['samples']}`, residual signs `{row['residual_signs']}`"
        )
    if exact:
        lines.extend(["", "## Exact Hits", ""])
        for row in exact[:20]:
            lines.append(f"- `{row['variant']}`")
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-csv", type=Path, default=DEFAULT_INPUT_CSV)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--stream-rows", action="store_true")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    source_rows = read_csv_rows(args.input_csv)
    variants = weight_variants()
    if args.stream_rows:
        with StreamingCsvWriter(output_csv) as stream:
            rows = build_variant_rows(
                source_rows,
                variants=variants,
                progress_every=args.progress_every,
                row_callback=stream.write_row,
            )
    else:
        rows = build_variant_rows(source_rows, variants=variants, progress_every=args.progress_every)
        append_csv_rows(output_csv, rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows, input_csv=args.input_csv, output_csv=output_csv))
    print(f"rows_written={output_csv}")
    print(f"summary_written={output_md}")
    print(f"row_count={len(rows)}")


if __name__ == "__main__":
    main()
