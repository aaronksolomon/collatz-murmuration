"""Single-flip finite-difference audit for reflected two-arc weights."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cycle_coordinate_vector
from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows, fraction_text, parse_fraction_text
from tools.probe_abc_layer2_reflected_two_arc_kernel import (
    in_forward_open_closed,
    interval_product,
    prefix_ones,
    read_csv_rows,
)

DEFAULT_INPUT_CSV = Path("working_data/abc_layer2/word_perturbation_obstruction_lower_to_7205_h64_20260704_rows.csv")
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/two_arc_single_flip_fd_small_20260704")
DEFAULT_SAMPLES = "149:93:0,149:93:3,485:305:0,485:305:8"


def parse_samples(spec: str) -> set[tuple[int, int, int]]:
    samples: set[tuple[int, int, int]] = set()
    for chunk in spec.split(","):
        item = chunk.strip()
        if not item:
            continue
        n_text, u_text, h_text = item.split(":")
        samples.add((int(n_text), int(u_text), int(h_text)))
    return samples


def bitword_tuple(text: str) -> tuple[int, ...]:
    return tuple(int(char) for char in text)


def required_weight_ratio(required: Fraction, candidate: Fraction) -> str:
    if candidate == 0:
        return ""
    return fraction_text(required / candidate)


def build_rows(source_rows: list[dict[str, str]], *, samples: set[tuple[int, int, int]]) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for source in source_rows:
        n = int(source["n"])
        u = int(source["u"])
        h = int(source["h"])
        if (n, u, h) not in samples:
            continue
        baseline_bits = bitword_tuple(source["segment_word_baseline"])
        defect_segment = bitword_tuple(source["segment_word_defect"])
        # The source CSV stores only the parent segment words.  This finite
        # difference is intentionally segment-local, so skip samples where the
        # requested flip support is not fully represented by that segment.
        if len(baseline_bits) != int(source["parent_P"]):
            raise ValueError("unexpected parent segment length")
        parent_p = int(source["parent_P"])
        s_h = int(source["rDelta"])
        mu_delta = parse_fraction_text(source["mu_delta"])
        a_delta = Fraction(3 ** (u - int(source["Delta"])), 1 << n)

        # Work in the parent segment coordinate 2..p.  For the finite
        # difference, embed the segment into a cyclic word padded by the
        # baseline endpoint zeros only for small diagnostic support.
        # This intentionally tests local weight shape, not a full-cycle exact
        # decomposition.
        local_n = parent_p
        local_s = (s_h - 2) % local_n
        base_profile = cycle_coordinate_vector(baseline_bits)
        defect_prefix = prefix_ones(defect_segment)
        for flip_index, (old_bit, new_bit) in enumerate(zip(baseline_bits, defect_segment, strict=True)):
            if old_bit == new_bit:
                continue
            single_bits = list(baseline_bits)
            single_bits[flip_index] = new_bit
            single_profile = cycle_coordinate_vector(tuple(single_bits))
            exact_delta = (single_profile[0] - base_profile[0]) - mu_delta * (
                single_profile[local_s] - base_profile[local_s]
            )
            kernel_phase = (flip_index + 1) % local_n
            r_k_to_2 = interval_product(defect_prefix, n=local_n, start=kernel_phase, stop=0)
            r_k_to_s = interval_product(defect_prefix, n=local_n, start=kernel_phase, stop=local_s)
            kernel = r_k_to_2 - mu_delta * r_k_to_s
            required_f = (1 - a_delta) * exact_delta / kernel if kernel != 0 else Fraction(0, 1)
            suffix_ones = sum(defect_segment[flip_index + 1 :]) + sum(defect_segment[:flip_index])
            candidate_suffix = Fraction((1 << flip_index) * (3**suffix_ones), 1)
            arc_i = int(in_forward_open_closed(start=0, stop=local_s, phase=kernel_phase, n=local_n))
            rows.append(
                {
                    "n": n,
                    "u": u,
                    "h": h,
                    "parent_P": parent_p,
                    "local_s": local_s,
                    "flip_index": flip_index,
                    "flip_direction": f"{old_bit}->{new_bit}",
                    "arc_I": arc_i,
                    "kernel": fraction_text(kernel),
                    "exact_delta": fraction_text(exact_delta),
                    "required_F": fraction_text(required_f),
                    "candidate_suffix_weight": fraction_text(candidate_suffix),
                    "required_over_candidate_suffix": required_weight_ratio(required_f, candidate_suffix),
                }
            )
    rows.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"]), int(row["flip_index"])))
    return rows


def summary_markdown(rows: list[dict[str, object]], *, output_csv: Path) -> str:
    ratios = sorted(
        {str(row["required_over_candidate_suffix"]) for row in rows if row["required_over_candidate_suffix"]}
    )
    return "\n".join(
        [
            "# Two-Arc Single-Flip Finite Difference",
            "",
            f"Rows: [{output_csv.name}]({output_csv.name})",
            "",
            "This is a small segment-local finite-difference probe, not a full-cycle proof object.",
            "",
            f"- rows emitted: `{len(rows)}`",
            f"- distinct `required_F / candidate_suffix_weight`: `{len(ratios)}`",
            f"- first ratios: `{ratios[:12]}`",
        ]
    ) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-csv", type=Path, default=DEFAULT_INPUT_CSV)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    parser.add_argument("--samples", default=DEFAULT_SAMPLES)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = build_rows(read_csv_rows(args.input_csv), samples=parse_samples(args.samples))
    output_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    output_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(output_csv, rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows, output_csv=output_csv))
    print(f"rows_written={output_csv}")
    print(f"summary_written={output_md}")
    print(f"row_count={len(rows)}")


if __name__ == "__main__":
    main()
