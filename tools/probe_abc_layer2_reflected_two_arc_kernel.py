"""Section 27 reflected two-arc kernel diagnostic for ABC Layer 2."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Callable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows, fraction_text, parse_fraction_text

DEFAULT_INPUT_CSV = Path("working_data/abc_layer2/word_perturbation_obstruction_lower_to_7205_h64_20260704_rows.csv")
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/reflected_two_arc_kernel_h64_20260704")


class StreamingCsvWriter:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.handle = None
        self.writer: csv.DictWriter | None = None

    def __enter__(self) -> "StreamingCsvWriter":
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.handle = self.path.open("w", newline="")
        return self

    def write_row(self, row: dict[str, object]) -> None:
        if self.handle is None:
            raise RuntimeError("streaming writer is not open")
        if self.writer is None:
            self.writer = csv.DictWriter(self.handle, fieldnames=list(row.keys()))
            self.writer.writeheader()
        self.writer.writerow(row)
        self.handle.flush()

    def __exit__(self, *_exc_info: object) -> None:
        if self.handle is not None:
            self.handle.close()


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def shifted_word(word: tuple[int, ...], *, shift: int) -> tuple[int, ...]:
    n = len(word)
    return tuple(word[(index + shift) % n] for index in range(n))


def prefix_ones(bits: tuple[int, ...]) -> tuple[int, ...]:
    total = 0
    values = [0]
    for bit in bits:
        total += bit
        values.append(total)
    return tuple(values)


def interval_ones(prefix: tuple[int, ...], *, n: int, start: int, stop: int) -> int:
    if stop >= start:
        return prefix[stop] - prefix[start]
    return (prefix[n] - prefix[start]) + prefix[stop]


def interval_product(prefix: tuple[int, ...], *, n: int, start: int, stop: int) -> Fraction:
    length = (stop - start) % n
    ones = interval_ones(prefix, n=n, start=start, stop=stop)
    return Fraction(3**ones, 1 << length)


def in_forward_open_closed(*, start: int, stop: int, phase: int, n: int) -> bool:
    if phase == start:
        return False
    return ((phase - start) % n) <= ((stop - start) % n)


def flip_weight(*, defect_prefix: tuple[int, ...], n: int, index: int) -> int:
    ones_after = interval_ones(defect_prefix, n=n, start=(index + 1) % n, stop=index)
    return (1 << index) * (3**ones_after)


def build_kernel_rows(  # noqa: C901
    source_rows: list[dict[str, str]],
    *,
    progress_every: int = 0,
    row_callback: Callable[[dict[str, object]], None] | None = None,
) -> list[dict[str, object]]:
    words: dict[tuple[int, int], tuple[int, ...]] = {}
    rows: list[dict[str, object]] = []
    total = len(source_rows)
    for index, source in enumerate(source_rows, start=1):
        n = int(source["n"])
        u = int(source["u"])
        baseline_u = int(source["baseline_u"])
        delta = int(source["Delta"])
        h = int(source["h"])
        p = int(source["p"])
        b = int(source["b"])
        s_h = int(source["rDelta"])

        baseline_word = words.setdefault((n, baseline_u), uniform_ab_parity_vector(n, baseline_u))
        defect_word = words.setdefault((n, u), uniform_ab_parity_vector(n, u))
        baseline_bits = shifted_word(baseline_word, shift=b)
        defect_bits = shifted_word(defect_word, shift=b)
        defect_prefix = prefix_ones(defect_bits)

        mu_delta = parse_fraction_text(source["mu_delta"])
        psi_0 = parse_fraction_text(source["Psi_0"])
        green_profile = parse_fraction_text(source["green_profile"])
        mu_sigma = parse_fraction_text(source["mu_sigma"])
        transport_drift = parse_fraction_text(source["transport_drift"])
        c_total = parse_fraction_text(source["C_total"])

        a_delta = Fraction(3 ** (u - delta), 1 << n)
        a_word = Fraction(3**u, 1 << n)
        r_2_to_s = interval_product(defect_prefix, n=n, start=2, stop=s_h)
        r_s_to_2 = interval_product(defect_prefix, n=n, start=s_h, stop=2)
        b_h = mu_delta * r_2_to_s
        c_i = 1 - b_h
        c_ii = a_delta / r_2_to_s - mu_delta

        arc_i_pos = arc_i_neg = arc_ii_pos = arc_ii_neg = 0
        aligned_flips = 0
        misaligned_flips = 0
        mass_i = 0
        mass_ii = 0
        for flip_index, (old_bit, new_bit) in enumerate(zip(baseline_bits, defect_bits, strict=True)):
            if old_bit == new_bit:
                continue
            sign = new_bit - old_bit
            weight = flip_weight(defect_prefix=defect_prefix, n=n, index=flip_index)
            kernel_phase = (flip_index + 1) % n
            if in_forward_open_closed(start=2, stop=s_h, phase=kernel_phase, n=n):
                mass_i += sign * weight
                if (c_i > 0 and sign > 0) or (c_i < 0 and sign < 0):
                    aligned_flips += 1
                else:
                    misaligned_flips += 1
                if sign > 0:
                    arc_i_pos += 1
                else:
                    arc_i_neg += 1
            else:
                mass_ii += sign * weight
                if (c_ii > 0 and sign > 0) or (c_ii < 0 and sign < 0):
                    aligned_flips += 1
                else:
                    misaligned_flips += 1
                if sign > 0:
                    arc_ii_pos += 1
                else:
                    arc_ii_neg += 1

        aligned_mass = c_i * mass_i + c_ii * mass_ii
        source_aligned_mass = (1 - a_delta) * (green_profile + mu_sigma)
        closure_rhs_net = (1 - a_delta) * (psi_0 - transport_drift)
        closure_margin = aligned_mass - closure_rhs_net
        closure_margin_source = source_aligned_mass - closure_rhs_net
        source_margin_direct = (1 - a_delta) * (c_total - psi_0)

        row = {
            "n": n,
            "u": u,
            "baseline_u": baseline_u,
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
            "R_2_to_s": fraction_text(r_2_to_s),
            "R_s_to_2": fraction_text(r_s_to_2),
            "R_product_minus_A_word": fraction_text((r_2_to_s * r_s_to_2) - a_word),
            "B_h": fraction_text(b_h),
            "good_sign_regime": int(a_delta < b_h < 1),
            "C_I": fraction_text(c_i),
            "C_II": fraction_text(c_ii),
            "arc_I_pos_flips": arc_i_pos,
            "arc_I_neg_flips": arc_i_neg,
            "arc_II_pos_flips": arc_ii_pos,
            "arc_II_neg_flips": arc_ii_neg,
            "arc_I_signed_flip_count": arc_i_pos - arc_i_neg,
            "arc_II_signed_flip_count": arc_ii_pos - arc_ii_neg,
            "kernel_aligned_flips": aligned_flips,
            "kernel_misaligned_flips": misaligned_flips,
            "kernel_alignment_balance": aligned_flips - misaligned_flips,
            "M_I": mass_i,
            "M_II": mass_ii,
            "aligned_mass": fraction_text(aligned_mass),
            "aligned_mass_source_net": fraction_text(source_aligned_mass),
            "aligned_mass_residual": fraction_text(aligned_mass - source_aligned_mass),
            "closure_rhs_net": fraction_text(closure_rhs_net),
            "closure_margin": fraction_text(closure_margin),
            "closure_margin_source_net": fraction_text(closure_margin_source),
            "source_margin_direct_residual": fraction_text(closure_margin_source - source_margin_direct),
            "closure_margin_positive": int(closure_margin > 0),
            "closure_margin_source_positive": int(closure_margin_source > 0),
        }
        rows.append(row)
        if row_callback is not None:
            row_callback(row)
        if progress_every > 0 and index % progress_every == 0:
            print(f"progress completed={index}/{total} row={n}:{u} h={h}", flush=True)
    rows.sort(key=lambda item: (int(item["n"]), int(item["u"]), int(item["h"])))
    return rows


def summary_markdown(rows: list[dict[str, object]], *, input_csv: Path, output_csv: Path) -> str:
    by_row: dict[tuple[int, int], list[dict[str, object]]] = defaultdict(list)
    for row in rows:
        by_row[(int(row["n"]), int(row["u"]))].append(row)
    lines = [
        "# Reflected Two-Arc Kernel Diagnostic",
        "",
        f"Input: [{input_csv.name}]({input_csv.name})",
        f"Rows: [{output_csv.name}]({output_csv.name})",
        "",
        "This first pass is word/CSV-derived and avoids profile reconstruction.",
        "`aligned_mass_residual` tests the tentative flip-mass normalization against the existing repointed identity.",
        "",
        "## Panel Summary",
        "",
        f"- samples: `{len(rows)}`",
        f"- good sign regime: `{sum(int(row['good_sign_regime']) for row in rows)}/{len(rows)}`",
        f"- source net closure margin positive: "
        f"`{sum(int(row['closure_margin_source_positive']) for row in rows)}/{len(rows)}`",
        f"- tentative mass closure margin positive: "
        f"`{sum(int(row['closure_margin_positive']) for row in rows)}/{len(rows)}`",
        f"- exact source margin residual zero: "
        f"`{sum(parse_fraction_text(str(row['source_margin_direct_residual'])) == 0 for row in rows)}/{len(rows)}`",
        "",
        "## Row Summary",
    ]
    for (n, u), items in sorted(by_row.items()):
        good = sum(int(row["good_sign_regime"]) for row in items)
        source_pos = sum(int(row["closure_margin_source_positive"]) for row in items)
        mass_pos = sum(int(row["closure_margin_positive"]) for row in items)
        kappas = sorted({int(row["kappa"]) for row in items})
        arc_i_pos = sorted({int(row["arc_I_pos_flips"]) for row in items})
        arc_i_neg = sorted({int(row["arc_I_neg_flips"]) for row in items})
        arc_ii_pos = sorted({int(row["arc_II_pos_flips"]) for row in items})
        arc_ii_neg = sorted({int(row["arc_II_neg_flips"]) for row in items})
        aligned_range = sorted({int(row["kernel_aligned_flips"]) for row in items})
        misaligned_range = sorted({int(row["kernel_misaligned_flips"]) for row in items})
        residual_zero = sum(parse_fraction_text(str(row["aligned_mass_residual"])) == 0 for row in items)
        lines.append(
            "- "
            f"`({n},{u})`: kappa `{kappas}`, good sign `{good}/{len(items)}`, "
            f"source closure `{source_pos}/{len(items)}`, tentative mass closure `{mass_pos}/{len(items)}`, "
            f"mass residual zero `{residual_zero}/{len(items)}`, "
            f"arc I +/- `{arc_i_pos}/{arc_i_neg}`, arc II +/- `{arc_ii_pos}/{arc_ii_neg}`, "
            f"aligned/misaligned `{aligned_range}/{misaligned_range}`"
        )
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
    if args.stream_rows:
        with StreamingCsvWriter(output_csv) as stream:
            rows = build_kernel_rows(source_rows, progress_every=args.progress_every, row_callback=stream.write_row)
    else:
        rows = build_kernel_rows(source_rows, progress_every=args.progress_every)
        append_csv_rows(output_csv, rows)
    output_md.parent.mkdir(parents=True, exist_ok=True)
    output_md.write_text(summary_markdown(rows, input_csv=args.input_csv, output_csv=output_csv))
    print(f"rows_written={output_csv}")
    print(f"summary_written={output_md}")
    print(f"row_count={len(rows)}")


if __name__ == "__main__":
    main()
