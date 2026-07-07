"""Gap-count structure for large-row L2-F27A complementary arcs."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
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
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/gap_count_structure_large_20260707")
DEFAULT_MIN_N = 1577

getcontext().prec = 100
LOG2_3 = Decimal(3).ln() / Decimal(2).ln()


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


def one_positions(word: str) -> list[int]:
    return [index for index, bit in enumerate(word) if bit == "1"]


def classify_gap_word(word: str) -> tuple[list[int], int, int]:
    ones = one_positions(word)
    if not ones:
        return [], 0, len(word)
    gaps = [right - left for left, right in zip(ones, ones[1:], strict=False)]
    endpoint_offset = ones[0] + (len(word) - ones[-1])
    return gaps, len(ones), endpoint_offset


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
        beatty = ceil_decimal(Decimal(sigma) * LOG2_3)
        margin = arc_length - beatty
        arc_word = cyclic_word(defect_bits, start=s_h, length=arc_length)
        gaps, ones_count, endpoint_offset = classify_gap_word(arc_word)
        gap_counts = Counter(gaps)
        n1 = gap_counts[1]
        n2 = gap_counts[2]
        ngt2 = sum(count for gap, count in gap_counts.items() if gap > 2)
        reconstructed_l = n1 + (2 * n2) + endpoint_offset
        required_n2 = beatty - arc_ones - endpoint_offset
        n2_margin = n2 - required_n2
        gap_word = "".join(str(gap) if gap <= 9 else "X" for gap in gaps)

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
                "U": arc_ones,
                "L": arc_length,
                "sigma": sigma,
                "beatty": beatty,
                "margin": margin,
                "N1": n1,
                "N2": n2,
                "N_gt_2": ngt2,
                "endpoint_offset": endpoint_offset,
                "reconstructed_L": reconstructed_l,
                "L_reconstruction_ok": int(reconstructed_l == arc_length),
                "U_equals_N1_plus_N2": int(arc_ones == n1 + n2),
                "U_minus_N1_N2": arc_ones - (n1 + n2),
                "required_N2": required_n2,
                "N2_margin": n2_margin,
                "gap_word": gap_word,
                "gap_word_prefix_80": gap_word[:80],
                "gap_word_suffix_80": gap_word[-80:],
                "gap_counts": dict(sorted(gap_counts.items())),
                "arc_word_prefix_50": arc_word[:50],
                "arc_word_suffix_50": arc_word[-50:],
                "segment_flip_signature": source.get("segment_flip_signature", ""),
                "segment_flip_count": source.get("segment_flip_count", ""),
            }
        )
        if progress_every > 0 and index % progress_every == 0:
            print(f"[progress] scanned={index}/{total} kept={len(output)} row=({n},{u}) h={h}", flush=True)

    output.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["Delta"]), int(row["h"])))
    return output, skipped


def summary_markdown(rows: list[dict[str, object]], skipped: Counter[str], *, prefix: Path, min_n: int) -> str:
    by_delta = Counter(int(row["Delta"]) for row in rows)
    by_margin = Counter(int(row["margin"]) for row in rows)
    by_delta_margin = Counter((int(row["Delta"]), int(row["margin"])) for row in rows)
    by_endpoint = Counter(int(row["endpoint_offset"]) for row in rows)
    by_n2_margin = Counter(int(row["N2_margin"]) for row in rows)
    zero_rows = [row for row in rows if int(row["margin"]) == 0]
    zero_gap_words = Counter(str(row["gap_word"]) for row in zero_rows)
    zero_gap_prefixes = Counter(str(row["gap_word_prefix_80"]) for row in zero_rows)
    min_n2_margin = min((int(row["N2_margin"]) for row in rows), default="")
    min_n2_by_delta: dict[int, int] = {}
    min_n2_by_margin: dict[int, int] = {}
    for delta in sorted(by_delta):
        min_n2_by_delta[delta] = min(int(row["N2_margin"]) for row in rows if int(row["Delta"]) == delta)
    for margin in sorted(by_margin):
        min_n2_by_margin[margin] = min(int(row["N2_margin"]) for row in rows if int(row["margin"]) == margin)

    lines = [
        "# Large-Row Complementary Arc Gap-Count Structure",
        "",
        f"Rows: [{prefix.name}_rows.csv]({prefix.name}_rows.csv)",
        f"Margin-zero rows: [{prefix.name}_margin_zero.csv]({prefix.name}_margin_zero.csv)",
        f"Summary: [{prefix.name}_summary.md]({prefix.name}_summary.md)",
        f"Log: [{prefix.name}.log]({prefix.name}.log)",
        "",
        "## Filter",
        "",
        f"- `n >= {min_n}`",
        "- nonseam on-arc rows",
        f"- skipped: `{dict(sorted(skipped.items()))}`",
        "",
        "## Counts",
        "",
        f"- rows: `{len(rows)}`",
        f"- counts by `Delta`: `{dict(sorted(by_delta.items()))}`",
        f"- counts by margin: `{dict(sorted(by_margin.items()))}`",
        f"- counts by `(Delta, margin)`: `{dict(sorted((str(key), value) for key, value in by_delta_margin.items()))}`",
        f"- all gaps only 1 or 2: `{sum(int(row['N_gt_2']) == 0 for row in rows)}/{len(rows)}`",
        f"- `L = N1 + 2*N2 + endpoint_offset`: "
        f"`{sum(int(row['L_reconstruction_ok']) for row in rows)}/{len(rows)}`",
        f"- `U = N1 + N2`: `{sum(int(row['U_equals_N1_plus_N2']) for row in rows)}/{len(rows)}`",
        f"- endpoint offsets: `{dict(sorted(by_endpoint.items()))}`",
        f"- min `N2_margin`: `{min_n2_margin}`",
        f"- `N2_margin` counts: `{dict(sorted(by_n2_margin.items()))}`",
        f"- min `N2_margin` by `Delta`: `{min_n2_by_delta}`",
        f"- min `N2_margin` by Beatty margin: `{min_n2_by_margin}`",
        "",
        "## Margin-Zero Gap Words",
        "",
        f"- margin-zero rows: `{len(zero_rows)}`",
        f"- unique full gap words: `{len(zero_gap_words)}`",
        f"- top full gap words: `{dict(zero_gap_words.most_common(5))}`",
        f"- unique gap-word prefixes length 80: `{len(zero_gap_prefixes)}`",
        f"- top gap-word prefixes length 80: `{dict(zero_gap_prefixes.most_common(8))}`",
        "",
        "## Interpretation",
        "",
        "The all-large-row gap alphabet is exactly `{1,2}`.  With this endpoint "
        "convention, `U=N1+N2+1`, so the derived `N2_margin` equals the Beatty "
        "margin plus one.  Margin-zero rows do not share a single full gap word, "
        "but their gap-word prefixes are concentrated in a small family.",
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
    zero_rows = [row for row in rows if int(row["margin"]) == 0]

    rows_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    zero_csv = args.output_prefix.parent / f"{args.output_prefix.name}_margin_zero.csv"
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    write_rows(rows_csv, rows)
    write_rows(zero_csv, zero_rows, fieldnames=list(rows[0]) if rows else None)
    summary_md.write_text(summary_markdown(rows, skipped, prefix=args.output_prefix, min_n=args.min_n))

    print(f"[done] rows={rows_csv} count={len(rows)}", flush=True)
    print(f"[done] margin_zero={zero_csv} count={len(zero_rows)}", flush=True)
    print(f"[done] summary={summary_md}", flush=True)


if __name__ == "__main__":
    main()
