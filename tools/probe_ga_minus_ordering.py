"""Enumerate all A/B gap vectors in positive-denominator rows with b>=2.

For each gap vector (g_0,...,g_{b-1}) with sum a:
  - construct the trough-rooted parity word B A^{g_0} B A^{g_1} ... B A^{g_{b-1}}
  - compute x_min = min_k x_k = min_k(rho_k / D)  (exact Fraction)
  - for each valid G_A^- move (src where g_src > 0):
      new_gaps = gap with one A moved from src to src-1 (mod b)
      delta = x_min(new_gaps) - x_min(old_gaps)

Report whether every non-maximal gap vector has at least one strictly improving move.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycle_analysis import upper_mechanical_gap_lengths
from collatz.cycles import (
    cycle_coordinate_vector,
    cycle_denominator,
    predecessor_gap_transfer,
)


def word_from_gap_vector(gaps: tuple[int, ...]) -> tuple[int, ...]:
    """Trough-rooted parity word: B A^{g_0} B A^{g_1} ... (cyclic)."""
    bits: list[int] = []
    for g in gaps:
        bits += [1, 1, 0]        # B = 110
        bits += [1, 0] * g       # A = 10, repeated g times
    return tuple(bits)


def x_min_for_gaps(gaps: tuple[int, ...]) -> Fraction:
    word = word_from_gap_vector(gaps)
    return min(cycle_coordinate_vector(word))


def all_gap_vectors(a: int, b: int) -> list[tuple[int, ...]]:
    """All compositions of a into b non-negative parts (stars and bars)."""
    if b == 0:
        return [()]
    if b == 1:
        return [(a,)]
    result: list[tuple[int, ...]] = []

    def _gen(remaining: int, slots: int, prefix: list[int]) -> None:
        if slots == 1:
            result.append(tuple(prefix + [remaining]))
            return
        for x in range(remaining + 1):
            _gen(remaining - x, slots - 1, prefix + [x])

    _gen(a, b, [])
    return result


@dataclass(frozen=True)
class MoveRecord:
    src: int
    new_gaps: tuple[int, ...]
    new_x_min: Fraction
    delta: Fraction   # new_x_min - old_x_min; positive = improving


@dataclass(frozen=True)
class GapRecord:
    gaps: tuple[int, ...]
    x_min: Fraction
    is_upper_mech: bool
    moves: tuple[MoveRecord, ...]

    @property
    def has_improving_move(self) -> bool:
        return any(m.delta > 0 for m in self.moves)

    @property
    def best_delta(self) -> Fraction | None:
        if not self.moves:
            return None
        return max(m.delta for m in self.moves)


def build_row(n: int, u: int) -> list[GapRecord]:
    v = n - u
    a = 2 * v - u
    b = u - v
    D = 2**n - 3**u
    if D <= 0 or b < 2 or a < 0:
        return []
    mech = upper_mechanical_gap_lengths(a, b)
    x_cache: dict[tuple[int, ...], Fraction] = {}

    def cached_x_min(gaps: tuple[int, ...]) -> Fraction:
        if gaps not in x_cache:
            x_cache[gaps] = x_min_for_gaps(gaps)
        return x_cache[gaps]

    records: list[GapRecord] = []
    for gaps in all_gap_vectors(a, b):
        gaps_t = tuple(gaps)
        xm = cached_x_min(gaps_t)
        moves: list[MoveRecord] = []
        for src in range(b):
            if gaps_t[src] == 0:
                continue
            new_gaps = predecessor_gap_transfer(gaps_t, src)
            new_xm = cached_x_min(new_gaps)
            moves.append(MoveRecord(
                src=src,
                new_gaps=new_gaps,
                new_x_min=new_xm,
                delta=new_xm - xm,
            ))
        records.append(GapRecord(
            gaps=gaps_t,
            x_min=xm,
            is_upper_mech=(gaps_t == mech),
            moves=tuple(moves),
        ))
    records.sort(key=lambda r: r.x_min)
    return records


def _fmt(v: Fraction) -> str:
    if v.denominator == 1:
        return str(v.numerator)
    return f"{v.numerator}/{v.denominator}"


def _fmt_delta(v: Fraction) -> str:
    s = "+" if v > 0 else ""
    if v.denominator == 1:
        return f"{s}{v.numerator}"
    return f"{s}{v.numerator}/{v.denominator}"


def print_report(
    rows: list[tuple[int, int]],
    *,
    b_min: int,
    output: TextIO,
) -> None:
    print("# G_A^- Ordering on A/B Gap Vectors", file=output)
    print(file=output)
    print(
        "For each positive-denominator row with b B-blocks and a A-blocks,",
        file=output,
    )
    print(
        "enumerate all gap vectors g=(g_0,...,g_{b-1}) and show x_min = min_k rho_k/D.",
        file=output,
    )
    print(
        "For each valid G_A^- move (transfer one A from slot src to slot src-1 mod b),",
        file=output,
    )
    print("show delta = x_min(new) - x_min(old).", file=output)
    print(file=output)

    all_well_ordered = True
    for n, u in rows:
        v = n - u
        a = 2 * v - u
        b = u - v
        D = 2**n - 3**u
        if D <= 0 or b < b_min or a < 0:
            continue
        records = build_row(n, u)
        if not records:
            continue

        mech = upper_mechanical_gap_lengths(a, b)
        mech_xmin = records[-1].x_min  # sorted ascending, so last = max

        row_well_ordered = all(
            r.has_improving_move for r in records if not r.is_upper_mech
        )
        all_well_ordered = all_well_ordered and row_well_ordered

        print(f"## Row (n={n}, u={u})  D={D}  a={a} b={b}", file=output)
        print(f"Upper mechanical: {mech}  x_min={_fmt(mech_xmin)}", file=output)
        print(f"Well-ordered by G_A^-: {'YES' if row_well_ordered else '**NO**'}", file=output)
        print(file=output)

        # header
        move_hdrs = "| ".join(f"src={src} delta" for src in range(b))
        print(f"| gaps | x_min | {move_hdrs} | improving? |", file=output)
        print("|---|---:|" + "---:|" * b + "---|", file=output)

        for r in records:
            marker = " ★" if r.is_upper_mech else ""
            deltas_by_src: dict[int, Fraction] = {m.src: m.delta for m in r.moves}
            delta_cells = " | ".join(
                _fmt_delta(deltas_by_src[src]) if src in deltas_by_src else "-"
                for src in range(b)
            )
            improving = (
                "—" if r.is_upper_mech
                else ("✓" if r.has_improving_move else "✗")
            )
            print(
                f"| {r.gaps}{marker} | {_fmt(r.x_min)} | {delta_cells} | {improving} |",
                file=output,
            )
        print(file=output)

    print(f"## Summary", file=output)
    print(
        f"All rows well-ordered by G_A^-: {'YES' if all_well_ordered else '**NO**'}",
        file=output,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-max", type=int, default=20)
    parser.add_argument("--b-min", type=int, default=2, help="Minimum b (B-block count)")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    rows = [
        (n, u)
        for n in range(4, args.n_max + 1)
        for u in range(1, n)
        if 2**n - 3**u > 0 and (u - (n - u)) >= args.b_min and 2 * (n - u) - u >= 0
    ]

    handle_ctx = args.output.open("w", encoding="utf-8") if args.output else None
    output = handle_ctx if handle_ctx else sys.stdout
    try:
        print_report(rows, b_min=args.b_min, output=output)
    finally:
        if handle_ctx:
            handle_ctx.close()

    if args.output:
        print(f"wrote: {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
