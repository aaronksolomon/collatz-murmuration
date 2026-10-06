"""Structural classifier for L2-F27A margin-zero complementary arcs."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import math
from collections import Counter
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
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/margin_zero_structure_20260707")
DEFAULT_MIN_N = 1577
WINDOW_RADIUS = 8
ARC_WORD_LIMIT = 900
PREFIX_LEN = 50
ONES_PREFIX_LIMIT = 200

getcontext().prec = 100
LOG2_3 = Decimal(3).ln() / Decimal(2).ln()
LOG3_2_FLOAT = math.log(2) / math.log(3)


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


def ceil_decimal(value: Decimal) -> int:
    return int(value.to_integral_value(rounding="ROUND_CEILING"))


def cyclic_word(bits: tuple[int, ...], *, start: int, length: int) -> str:
    n = len(bits)
    return "".join(str(bits[(start + offset) % n]) for offset in range(length))


def cyclic_window(bits: tuple[int, ...], *, center: int, radius: int = WINDOW_RADIUS) -> str:
    n = len(bits)
    return "".join(str(bits[(center + offset) % n]) for offset in range(-radius, radius + 1))


def one_positions(word: str, *, limit: int | None = None) -> list[int]:
    scan = word if limit is None else word[:limit]
    return [index for index, bit in enumerate(scan) if bit == "1"]


def gaps_between(values: list[int]) -> list[int]:
    return [right - left for left, right in zip(values, values[1:], strict=False)]


def intersect_intervals(
    intervals: list[tuple[float, float]], new_intervals: list[tuple[float, float]]
) -> list[tuple[float, float]]:
    result: list[tuple[float, float]] = []
    for left, right in intervals:
        for new_left, new_right in new_intervals:
            merged_left = max(left, new_left)
            merged_right = min(right, new_right)
            if merged_left < merged_right:
                result.append((merged_left, merged_right))
    return result


def shifted_threshold_intervals(*, shift: float, want_one: bool, alpha: float) -> list[tuple[float, float]]:
    threshold = 1.0 - alpha
    if want_one:
        base = [(threshold, 1.0)]
    else:
        base = [(0.0, threshold)]
    shifted: list[tuple[float, float]] = []
    for left, right in base:
        shifted_left = (left - shift) % 1.0
        shifted_right = (right - shift) % 1.0
        if shifted_left < shifted_right:
            shifted.append((shifted_left, shifted_right))
        else:
            shifted.append((shifted_left, 1.0))
            shifted.append((0.0, shifted_right))
    return shifted


def mechanical_factor_interval(word: str, *, alpha: float, complement: bool = False) -> tuple[bool, float]:
    intervals = [(0.0, 1.0)]
    for index, char in enumerate(word):
        bit = int(char)
        if complement:
            bit = 1 - bit
        shift = (index * alpha) % 1.0
        intervals = intersect_intervals(
            intervals,
            shifted_threshold_intervals(shift=shift, want_one=bool(bit), alpha=alpha),
        )
        if not intervals:
            return False, 0.0
    max_width = max((right - left for left, right in intervals), default=0.0)
    return True, max_width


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
        if delta != 1:
            skipped["Delta_not_1"] += 1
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
        beatty = ceil_decimal(Decimal(sigma) * LOG2_3)
        margin = arc_length - beatty
        if margin != 0:
            skipped["margin_not_0"] += 1
            continue

        arc_word = cyclic_word(defect_bits, start=s_h, length=arc_length)
        ones_first_200 = one_positions(arc_word, limit=ONES_PREFIX_LIMIT)
        ones_all = one_positions(arc_word)
        lower_factor, lower_width = mechanical_factor_interval(arc_word, alpha=LOG3_2_FLOAT)
        upper_factor_complement, upper_width_complement = mechanical_factor_interval(
            arc_word, alpha=LOG3_2_FLOAT, complement=True
        )
        local_s_h_window = cyclic_window(defect_bits, center=s_h)
        local_p_window = cyclic_window(defect_bits, center=p)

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
                "U": arc_ones,
                "L": arc_length,
                "sigma": sigma,
                "beatty": beatty,
                "margin": margin,
                "full_local_s_h_window": local_s_h_window,
                "local_p_window": local_p_window,
                "arc_word": arc_word if arc_length <= ARC_WORD_LIMIT else "",
                "arc_word_length": arc_length,
                "arc_word_prefix_50": arc_word[:PREFIX_LEN],
                "arc_word_suffix_50": arc_word[-PREFIX_LEN:],
                "ones_positions_first_200": " ".join(str(value) for value in ones_first_200),
                "gaps_between_ones_first_200": " ".join(str(value) for value in gaps_between(ones_first_200)),
                "gaps_between_all_ones_counts": dict(Counter(gaps_between(ones_all))),
                "is_lower_mechanical_factor_log3_2": int(lower_factor),
                "lower_mechanical_beta_interval_width": f"{lower_width:.17g}",
                "is_complement_upper_mechanical_factor_log3_2": int(upper_factor_complement),
                "complement_upper_mechanical_beta_interval_width": f"{upper_width_complement:.17g}",
                "s_h_minus_p": (s_h - p) % n,
                "h_mod_19": h % 19,
                "h_mod_27": h % 27,
                "segment_flip_signature": source.get("segment_flip_signature", ""),
                "segment_flip_count": source.get("segment_flip_count", ""),
                "segment_flip_positions": source.get("segment_flip_positions", ""),
            }
        )

        if progress_every > 0 and index % progress_every == 0:
            print(f"[progress] scanned={index}/{total} kept={len(output)} row=({n},{u}) h={h}", flush=True)

    output.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["h"])))
    return output, skipped


def summary_markdown(rows: list[dict[str, object]], skipped: Counter[str], *, prefix: Path, min_n: int) -> str:
    by_n = Counter(int(row["n"]) for row in rows)
    by_h = Counter(int(row["h"]) for row in rows)
    by_s_window = Counter(str(row["full_local_s_h_window"]) for row in rows)
    by_p_window = Counter(str(row["local_p_window"]) for row in rows)
    by_prefix = Counter(str(row["arc_word_prefix_50"]) for row in rows)
    by_suffix = Counter(str(row["arc_word_suffix_50"]) for row in rows)
    lower_factor_count = sum(int(row["is_lower_mechanical_factor_log3_2"]) for row in rows)
    complement_factor_count = sum(int(row["is_complement_upper_mechanical_factor_log3_2"]) for row in rows)
    gap_counts: Counter[str] = Counter()
    for row in rows:
        gap_counts.update(str(row["gaps_between_all_ones_counts"]).split(", "))

    lines = [
        "# Margin-Zero Complementary Arc Structure",
        "",
        f"Rows: [{prefix.name}_rows.csv]({prefix.name}_rows.csv)",
        f"Summary: [{prefix.name}_summary.md]({prefix.name}_summary.md)",
        f"Log: [{prefix.name}.log]({prefix.name}.log)",
        "",
        "## Filter",
        "",
        f"- `n >= {min_n}`",
        "- `margin = 0`",
        "- `Delta = 1`",
        f"- skipped: `{dict(sorted(skipped.items()))}`",
        "",
        "## Counts",
        "",
        f"- rows: `{len(rows)}`",
        f"- by `n`: `{dict(sorted(by_n.items()))}`",
        f"- unique `h`: `{len(by_h)}`",
        f"- local `s_h` windows: `{dict(sorted(by_s_window.items()))}`",
        f"- top local `p` windows: `{dict(by_p_window.most_common(10))}`",
        f"- top arc prefixes length 50: `{dict(by_prefix.most_common(5))}`",
        f"- top arc suffixes length 50: `{dict(by_suffix.most_common(5))}`",
        f"- lower mechanical factor at slope `log_3 2`: `{lower_factor_count}/{len(rows)}`",
        f"- complemented word lower-mechanical factor at slope `log_3 2`: "
        f"`{complement_factor_count}/{len(rows)}`",
        "",
        "## Interpretation",
        "",
        "The fixed `s_h` window is unique across all margin-zero rows.  The arc "
        "prefix is also highly structured, while the `p` window varies over a "
        "small family.  The raw finite-word mechanical-factor test at slope "
        "`log_3 2` does not classify these arc words as direct lower mechanical "
        "factors, so the structural lemma likely needs the row mechanical slope "
        "plus the Beatty denominator comparison, not a direct substitution of "
        "slope `log_3 2` for the word itself.",
    ]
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
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    write_rows(rows_csv, rows)
    summary_md.write_text(summary_markdown(rows, skipped, prefix=args.output_prefix, min_n=args.min_n))

    print(f"[done] rows={rows_csv} count={len(rows)}", flush=True)
    print(f"[done] summary={summary_md}", flush=True)


if __name__ == "__main__":
    main()
