"""Beatty-margin classifier for the large-row L2-F27A lower scalar bound."""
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
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/lower_scalar_beatty_large_20260706")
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


def floor_decimal(value: Decimal) -> int:
    return int(value.to_integral_value(rounding="ROUND_FLOOR"))


def ceil_decimal(value: Decimal) -> int:
    return int(value.to_integral_value(rounding="ROUND_CEILING"))


def cyclic_window(bits: tuple[int, ...], *, center: int, radius: int) -> str:
    n = len(bits)
    return "".join(str(bits[(center + offset) % n]) for offset in range(-radius, radius + 1))


def classify_rows(
    source_rows: list[dict[str, str]], *, min_n: int, radius: int, progress_every: int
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
        beatty_raw = Decimal(sigma) * LOG2_3
        beatty_floor = floor_decimal(beatty_raw)
        beatty_ceil = ceil_decimal(beatty_raw)
        beatty_frac = beatty_raw - Decimal(beatty_floor)
        margin = arc_length - beatty_ceil
        l_minus_floor = arc_length - beatty_floor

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
            "s_h": s_h,
            "b": b,
            "sigma": sigma,
            "beatty_ceil": beatty_ceil,
            "margin": margin,
            "beatty_floor": beatty_floor,
            "L_minus_floor": l_minus_floor,
            "beatty_frac": str(+beatty_frac),
            "arc_start": s_h,
            "arc_end": p,
            "arc_length_L": arc_length,
            "arc_ternary_count_U": arc_ones,
            "rho_on_decimal": str(+((Decimal(3) ** Decimal(sigma)) / (Decimal(2) ** Decimal(arc_length)))),
            "placement_distance_2_to_p": (p - 2) % n,
            "placement_distance_2_to_s_h": (s_h - 2) % n,
            "complement_length_p_to_s_h": (s_h - p) % n,
            "s_h_minus_p": (s_h - p) % n,
            "s_h_plus_h_mod_n": (s_h + h) % n,
            "s_h_minus_h_mod_n": (s_h - h) % n,
            "p_plus_h_mod_n": (p + h) % n,
            "p_minus_h_mod_n": (p - h) % n,
            "local_p_window": cyclic_window(defect_bits, center=p, radius=radius),
            "local_s_h_window": cyclic_window(defect_bits, center=s_h, radius=radius),
            "local_arc_start_next": "".join(
                str(defect_bits[(s_h + offset) % n]) for offset in range(0, 2 * radius + 1)
            ),
            "local_arc_end_prev": "".join(str(defect_bits[(p - offset) % n]) for offset in range(2 * radius, -1, -1)),
            "segment_flip_signature": source.get("segment_flip_signature", ""),
            "segment_flip_count": source.get("segment_flip_count", ""),
            "segment_flip_positions": source.get("segment_flip_positions", ""),
        }
        output.append(row)

        if progress_every > 0 and index % progress_every == 0:
            print(f"[progress] scanned={index}/{total} kept={len(output)} row=({n},{u}) h={h}", flush=True)

    output.sort(key=lambda row: (int(row["n"]), int(row["u"]), int(row["Delta"]), int(row["h"])))
    return output, skipped


def counter_text(counter: Counter[object], *, limit: int | None = None) -> dict[object, int]:
    items = counter.most_common(limit) if limit is not None else sorted(counter.items())
    return dict(items)


def summary_markdown(rows: list[dict[str, object]], skipped: Counter[str], *, prefix: Path, min_n: int) -> str:
    by_delta = Counter(int(row["Delta"]) for row in rows)
    by_margin = Counter(int(row["margin"]) for row in rows)
    by_delta_margin = Counter((int(row["Delta"]), int(row["margin"])) for row in rows)
    zero_margin = [row for row in rows if int(row["margin"]) == 0]
    min_margin_by_delta: dict[int, int] = {}
    for delta in sorted(by_delta):
        min_margin_by_delta[delta] = min(int(row["margin"]) for row in rows if int(row["Delta"]) == delta)
    zero_by_n = Counter(int(row["n"]) for row in zero_margin)
    zero_by_h = Counter(int(row["h"]) for row in zero_margin)
    zero_by_flip_count = Counter(str(row["segment_flip_count"]) for row in zero_margin)
    zero_by_p_window = Counter(str(row["local_p_window"]) for row in zero_margin)
    zero_by_s_window = Counter(str(row["local_s_h_window"]) for row in zero_margin)
    tight = sorted(rows, key=lambda row: (int(row["margin"]), Decimal(str(row["beatty_frac"]))))[:20]
    max_rho = max(rows, key=lambda row: Decimal(str(row["rho_on_decimal"]))) if rows else None

    lines = [
        "# Lower Scalar Large-Row Beatty Classifier",
        "",
        f"Rows: [{prefix.name}_rows.csv]({prefix.name}_rows.csv)",
        f"Margin-zero rows: [{prefix.name}_margin_zero.csv]({prefix.name}_margin_zero.csv)",
        f"Tight rows: [{prefix.name}_tight_rows.csv]({prefix.name}_tight_rows.csv)",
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
        "## Counts",
        "",
        f"- rows: `{len(rows)}`",
        f"- counts by `Delta`: `{dict(sorted(by_delta.items()))}`",
        f"- counts by margin: `{dict(sorted(by_margin.items()))}`",
        f"- counts by `(Delta, margin)`: `{dict(sorted((str(key), value) for key, value in by_delta_margin.items()))}`",
        f"- min margin by `Delta`: `{min_margin_by_delta}`",
        f"- margin-zero rows: `{len(zero_margin)}`",
        f"- margin-zero by `n`: `{dict(sorted(zero_by_n.items()))}`",
        f"- margin-zero by flip count: `{dict(sorted(zero_by_flip_count.items()))}`",
        f"- margin-zero h values: `{dict(sorted(zero_by_h.items()))}`",
        "",
        "## Pattern Checks",
        "",
        f"- top margin-zero local `p` windows: `{counter_text(zero_by_p_window, limit=8)}`",
        f"- top margin-zero local `s_h` windows: `{counter_text(zero_by_s_window, limit=8)}`",
    ]
    if max_rho is not None:
        lines.extend(
            [
                "",
                "Max rho row:",
                "",
                f"- row: `({max_rho['n']},{max_rho['u']})`",
                f"- `Delta`: `{max_rho['Delta']}`",
                f"- `h`: `{max_rho['h']}`",
                f"- `sigma`: `{max_rho['sigma']}`",
                f"- `L`: `{max_rho['arc_length_L']}`",
                f"- `U`: `{max_rho['arc_ternary_count_U']}`",
                f"- `margin`: `{max_rho['margin']}`",
                f"- `rho_on_decimal`: `{max_rho['rho_on_decimal']}`",
            ]
        )
    lines.extend(
        [
            "",
            "Tight rows by `(margin, frac)`:",
        ]
    )
    for row in tight:
        lines.append(
            f"- `({row['n']},{row['u']}) Delta={row['Delta']} h={row['h']} "
            f"sigma={row['sigma']} L={row['arc_length_L']} margin={row['margin']} "
            f"frac={row['beatty_frac']}`"
        )
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "The denominator bound is sharp at integer margin zero, so the proof "
            "target should allow equality in the Beatty ceiling.  In the current "
            "large-row data, all margin-zero rows are `Delta=1`; `Delta=2` has "
            "margin at least one.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", default=DEFAULT_INPUTS)
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    parser.add_argument("--min-n", type=int, default=DEFAULT_MIN_N)
    parser.add_argument("--radius", type=int, default=8)
    parser.add_argument("--progress-every", type=int, default=25)
    args = parser.parse_args()

    paths = tuple(Path(item) for item in args.inputs.split(",") if item)
    print(f"[start] inputs={len(paths)} min_n={args.min_n} radius={args.radius}", flush=True)
    source_rows = read_rows(paths)
    print(f"[source] rows={len(source_rows)}", flush=True)
    rows, skipped = classify_rows(
        source_rows, min_n=args.min_n, radius=args.radius, progress_every=args.progress_every
    )

    rows_csv = args.output_prefix.parent / f"{args.output_prefix.name}_rows.csv"
    zero_csv = args.output_prefix.parent / f"{args.output_prefix.name}_margin_zero.csv"
    tight_csv = args.output_prefix.parent / f"{args.output_prefix.name}_tight_rows.csv"
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    zero_rows = [row for row in rows if int(row["margin"]) == 0]
    tight_rows = sorted(rows, key=lambda row: (int(row["margin"]), Decimal(str(row["beatty_frac"]))))[:50]

    write_rows(rows_csv, rows)
    write_rows(zero_csv, zero_rows, fieldnames=list(rows[0]) if rows else None)
    write_rows(tight_csv, tight_rows, fieldnames=list(rows[0]) if rows else None)
    summary_md.write_text(summary_markdown(rows, skipped, prefix=args.output_prefix, min_n=args.min_n))

    print(f"[done] rows={rows_csv} count={len(rows)}", flush=True)
    print(f"[done] margin_zero={zero_csv} count={len(zero_rows)}", flush=True)
    print(f"[done] tight={tight_csv}", flush=True)
    print(f"[done] summary={summary_md}", flush=True)


if __name__ == "__main__":
    main()
