"""Enumerate rooted primitive necklaces for n=2..10 with rho, center defect, and G_A^- envelope.

For each positive-denominator row (n, u) with n in [n_min, n_max]:
  - enumerate canonical primitive binary necklaces with exactly u ones
  - compute rho vector, rank by descending rho_min
  - compute center defect relative to the AB reference word
  - for AB-admissible words: gap representation, ceiling envelope, worst G_A^- trough delta

"Rooted primitive" here means: one canonical (lex-max rotation) representative per necklace
class, restricted to words whose minimal cyclic period equals n (i.e. not a proper power).

Center defect (nG):
    centered = max(0, max_k [ (x_AB_k - x_AB_min) - (x_k - x_min) ])
    nG = n * centered / x_AB_min

G_A^- envelope:
    For AB-admissible words with b >= 1 B-blocks and a A-blocks (rooted at trough):
    ceiling_env = gap_ceiling_envelope_x(a, b)   [max achievable x_min in family]
    ga_worst    = min over valid source gaps of min(gap_transfer_delta_profile(gaps, src))
                  [most damaging single-step predecessor transfer to any B-boundary]
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycle_analysis import (
    gap_ceiling_envelope_x,
    gap_transfer_delta_profile,
    rooted_block_pattern,
)
from collatz.cycles import (
    a_run_lengths_between_b_blocks,
    ab_block_pattern,
    all_words_with_u,
    canonical_parity_vector,
    cycle_coordinate_vector,
    cycle_denominator,
    has_consecutive_zeros,
    max_one_run_length,
    one_count,
    rho_vector,
    rotate_parity_vector,
    uniform_ab_parity_vector,
)
from tools.classify_primitive_cycles import is_primitive_word


def _as_str(word: tuple[int, ...]) -> str:
    return "".join(str(b) for b in word)


def _trough_root(word: tuple[int, ...]) -> tuple[int, ...]:
    """Return the rotation of word starting at its minimum cycle coordinate."""
    xs = cycle_coordinate_vector(word)
    start = list(xs).index(min(xs))
    return rotate_parity_vector(word, start)


@dataclass(frozen=True)
class WordRecord:
    n: int
    u: int
    D: int
    canonical: str
    rooted: str
    rho_min: int
    x_min: Fraction          # rho_min / D = min cycle coordinate
    rho_vec: tuple[int, ...]
    rank: int
    floor_ratio: float       # x_min / x_min(AB)
    center_defect_n: float
    struct_class: str
    gap_lengths: tuple[int, ...] | None
    a_count: int | None
    b_count: int | None
    ceiling_env: Fraction | None
    ceiling_gap: Fraction | None
    ga_worst_delta: Fraction | None


def _struct_class(word: tuple[int, ...]) -> str:
    if has_consecutive_zeros(word):
        return "has_00"
    if max_one_run_length(word) >= 3:
        return "long_run"
    return "ab"


def _compute_center_defect(
    word: tuple[int, ...],
    ab_xs: tuple[Fraction, ...],
    ab_floor: Fraction,
) -> float:
    n = len(word)
    xs = cycle_coordinate_vector(word)
    x_min = min(xs)
    if ab_floor <= 0:
        return float("nan")
    # Minimize center defect over all cyclic alignments of word vs AB reference.
    # Rotating word by s shifts its coordinate vector by s positions.
    best: Fraction | None = None
    for s in range(n):
        defects = [(ab_xs[k] - ab_floor) - (xs[(k + s) % n] - x_min) for k in range(n)]
        centered = max(Fraction(0), *defects)
        if best is None or centered < best:
            best = centered
    return n * float(best / ab_floor)  # type: ignore[arg-type]


def _ga_minus_envelope(
    word: tuple[int, ...],
) -> tuple[tuple[int, ...], int, int, Fraction, Fraction, Fraction | None]:
    """Return (gap_lengths, a_count, b_count, ceiling_env, ceiling_gap, ga_worst) for an AB word."""
    xs = cycle_coordinate_vector(word)
    x_min = min(xs)
    block_pat = ab_block_pattern(word)
    rooted = rooted_block_pattern(block_pat)
    gaps = a_run_lengths_between_b_blocks(rooted)
    a_count = sum(gaps)
    b_count = len(gaps)
    ceiling = gap_ceiling_envelope_x(a_count, b_count)
    ceiling_gap = ceiling - x_min
    # worst G_A^- move: minimum delta across all boundaries under all valid transfers
    worst: Fraction | None = None
    for src in range(b_count):
        if gaps[src] == 0:
            continue
        deltas = gap_transfer_delta_profile(gaps, src)
        local_min = min(deltas)
        if worst is None or local_min < worst:
            worst = local_min
    return gaps, a_count, b_count, ceiling, ceiling_gap, worst


def build_row_records(n: int, u: int) -> list[WordRecord]:
    D = 2**n - 3**u
    if D <= 0:
        return []
    # AB reference: may not exist for rows with u < ceil(n/2) approx
    try:
        ab_word = uniform_ab_parity_vector(n, u)
        ab_xs: tuple[Fraction, ...] | None = cycle_coordinate_vector(ab_word)
        ab_floor: Fraction | None = min(ab_xs)
    except ValueError:
        ab_xs = None
        ab_floor = None

    seen: set[tuple[int, ...]] = set()
    entries: list[tuple[tuple[int, ...], int]] = []
    for seq in all_words_with_u(n, u):
        canonical = canonical_parity_vector(seq)
        if canonical in seen:
            continue
        seen.add(canonical)
        if not is_primitive_word(canonical):
            continue
        rho_min = min(rho_vector(canonical))
        entries.append((canonical, rho_min))

    entries.sort(key=lambda x: (-x[1], _as_str(x[0])))

    records: list[WordRecord] = []
    for rank, (canonical, rho_min_val) in enumerate(entries, start=1):
        rhos = rho_vector(canonical)
        sc = _struct_class(canonical)
        center_defect = (
            _compute_center_defect(canonical, ab_xs, ab_floor)
            if ab_xs is not None and ab_floor is not None
            else float("nan")
        )
        xs = cycle_coordinate_vector(canonical)
        x_min = min(xs)
        floor_ratio = (
            float(x_min / ab_floor)
            if ab_floor is not None and ab_floor > 0
            else float("nan")
        )
        rooted = _trough_root(canonical)

        gap_lengths = a_count = b_count = ceiling = cgap = worst = None
        if sc == "ab":
            try:
                gap_lengths, a_count, b_count, ceiling, cgap, worst = _ga_minus_envelope(canonical)
            except (ValueError, ZeroDivisionError):
                pass

        records.append(WordRecord(
            n=n,
            u=u,
            D=D,
            canonical=_as_str(canonical),
            rooted=_as_str(rooted),
            rho_min=rho_min_val,
            x_min=x_min,
            rho_vec=rhos,
            rank=rank,
            floor_ratio=floor_ratio,
            center_defect_n=center_defect,
            struct_class=sc,
            gap_lengths=gap_lengths,
            a_count=a_count,
            b_count=b_count,
            ceiling_env=ceiling,
            ceiling_gap=cgap,
            ga_worst_delta=worst,
        ))
    return records


def _fmt_frac(v: Fraction | None, digits: int = 4) -> str:
    if v is None:
        return "-"
    return f"{float(v):.{digits}f}"


def _fmt_frac_exact(v: Fraction | None) -> str:
    """Format a Fraction as 'p/q' (or 'p' when q=1)."""
    if v is None:
        return "-"
    if v.denominator == 1:
        return str(v.numerator)
    return f"{v.numerator}/{v.denominator}"


def _fmt_float(v: float, digits: int = 4) -> str:
    if v != v:  # nan
        return "-"
    return f"{v:.{digits}f}"


def print_report(
    all_records: list[WordRecord],
    *,
    show_rho_vec: bool,
    output: TextIO,
) -> None:
    print("# Local Ladder Small-Word Enumeration", file=output)
    print(file=output)
    print(
        "Rooted primitive necklaces for n=2..10, all positive-denominator (n,u) rows.",
        file=output,
    )
    print("x_min = min_i(rho_i/D) = min cycle coordinate (ranked descending; AB word achieves row max).", file=output)
    print("Center defect nG = n·max(0,max_k[(AB_k−AB_min)−(x_k−x_min)])/AB_min (alignment-minimized).", file=output)
    print(
        "G_A^- worst = min delta at any B-boundary under all single-step predecessor transfers.",
        file=output,
    )
    print(file=output)

    from itertools import groupby
    key = lambda r: (r.n, r.u)
    for (n, u), group in groupby(all_records, key=key):
        rows = list(group)
        D = rows[0].D
        print(f"## Row (n={n}, u={u})  D={D}", file=output)
        print(file=output)
        header = (
            "| rank | canonical | rooted | x_min | nG | floor | struct "
            "| gaps(a,b) | ceil_env | ga_worst |"
        )
        sep = "|---:|---|---|---:|---:|---:|---|---|---:|---:|"
        if show_rho_vec:
            header = "| rank | canonical | rooted | rho_vec | x_min | nG | floor | struct | gaps(a,b) | ceil_env | ga_worst |"
            sep = "|---:|---|---|---|---:|---:|---:|---|---|---:|---:|"
        print(header, file=output)
        print(sep, file=output)
        for r in rows:
            gaps_str = (
                "-" if r.gap_lengths is None
                else f"{r.gap_lengths} a={r.a_count},b={r.b_count}"
            )
            x_min_str = _fmt_frac_exact(r.x_min)
            if show_rho_vec:
                rho_str = f"({','.join(str(x) for x in r.rho_vec)})"
                print(
                    f"| {r.rank} | `{r.canonical}` | `{r.rooted}` "
                    f"| {rho_str} | {x_min_str} "
                    f"| {_fmt_float(r.center_defect_n)} | {_fmt_float(r.floor_ratio)} "
                    f"| {r.struct_class} | {gaps_str} "
                    f"| {_fmt_frac(r.ceiling_env)} | {_fmt_frac(r.ga_worst_delta)} |",
                    file=output,
                )
            else:
                print(
                    f"| {r.rank} | `{r.canonical}` | `{r.rooted}` "
                    f"| {x_min_str} "
                    f"| {_fmt_float(r.center_defect_n)} | {_fmt_float(r.floor_ratio)} "
                    f"| {r.struct_class} | {gaps_str} "
                    f"| {_fmt_frac(r.ceiling_env)} | {_fmt_frac(r.ga_worst_delta)} |",
                    file=output,
                )
        print(file=output)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-min", type=int, default=2)
    parser.add_argument("--n-max", type=int, default=10)
    parser.add_argument("--rho-vec", action="store_true", help="Show full rho vector")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.n_min < 1:
        raise SystemExit("--n-min must be >= 1")
    if args.n_max < args.n_min:
        raise SystemExit("--n-max must be >= --n-min")

    all_records: list[WordRecord] = []
    for n in range(args.n_min, args.n_max + 1):
        for u in range(1, n):
            all_records.extend(build_row_records(n, u))

    handle_ctx = (
        args.output.open("w", encoding="utf-8") if args.output else None
    )
    output = handle_ctx if handle_ctx else sys.stdout
    try:
        print_report(all_records, show_rho_vec=args.rho_vec, output=output)
    finally:
        if handle_ctx:
            handle_ctx.close()

    if args.output:
        print(f"wrote: {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
