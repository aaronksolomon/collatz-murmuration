"""Row-guided random probe for small-offset generalized mx+q cycles."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import heapq
import random
from dataclasses import dataclass
from math import gcd, log2
from time import perf_counter
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cycle_coordinate_vector
from tools.classify_primitive_cycles import binary_necklaces, is_primitive_word
from tools.probe_latin_affine_ordering import latin_records


@dataclass(frozen=True)
class CandidateRow:
    """One fixed generalized row worth sampling."""

    multiplier: int
    length: int
    odd_steps: int
    denominator: int
    pressure: float
    eligible_offsets: tuple[int, ...]


@dataclass(frozen=True)
class LowQHit:
    """One verified small-offset cycle."""

    multiplier: int
    offset: int
    length: int
    odd_steps: int
    word: tuple[int, ...]
    denominator: int
    absorbed: int
    sign: str
    coordinates: tuple[int, ...]


@dataclass(frozen=True)
class RowScanStats:
    """Summary statistics for one scanned row."""

    row: CandidateRow
    mode: str
    tested: int
    hits: int
    min_q_abs: int | None
    mean_log2_q_abs: float | None
    min_hit_q_abs: int | None


def compact_word(word: tuple[int, ...]) -> str:
    """Return a compact bit string."""
    return "".join(str(bit) for bit in word)


def canonical_rotation(word: tuple[int, ...]) -> tuple[int, ...]:
    """Return the lexicographically least cyclic rotation."""
    return min(word[shift:] + word[:shift] for shift in range(len(word)))


def row_denominator(*, multiplier: int, length: int, odd_steps: int) -> int:
    """Return the fixed-row denominator ``2**n - m**u``."""
    return 2**length - multiplier**odd_steps


def eligible_offsets(denominator: int, max_offset: int) -> tuple[int, ...]:
    """Return odd positive offsets <= max_offset that divide ``abs(denominator)``."""
    d_abs = abs(denominator)
    return tuple(offset for offset in range(1, max_offset + 1, 2) if d_abs % offset == 0)


def row_pressure(denominator: int, offsets: Iterable[int]) -> float:
    """Return a random-residue estimate for small-q divisibility pressure."""
    d_abs = abs(denominator)
    return sum(offset / d_abs for offset in offsets)


def denominator_matches_offset_sign(denominator: int, offset_sign: str) -> bool:
    """Return whether a denominator can realize the requested signed offset."""
    if denominator == 0:
        return False
    if offset_sign == "any":
        return True
    if offset_sign == "positive":
        return denominator > 0
    if offset_sign == "negative":
        return denominator < 0
    raise ValueError(f"unknown offset sign: {offset_sign}")


def build_candidate_rows(
    *,
    max_multiplier: int,
    multipliers: tuple[int, ...] | None = None,
    max_length: int,
    max_offset: int,
    min_length: int,
    offset_sign: str,
) -> tuple[CandidateRow, ...]:
    """Return row candidates sorted by estimated random-residue pressure."""
    rows: list[CandidateRow] = []
    multiplier_values = multipliers or tuple(range(3, max_multiplier + 1, 2))
    for multiplier in multiplier_values:
        for length in range(max(1, min_length), max_length + 1):
            for odd_steps in range(1, length + 1):
                denominator = row_denominator(
                    multiplier=multiplier,
                    length=length,
                    odd_steps=odd_steps,
                )
                if not denominator_matches_offset_sign(denominator, offset_sign):
                    continue
                offsets = eligible_offsets(denominator, max_offset)
                if not offsets:
                    continue
                rows.append(
                    CandidateRow(
                        multiplier=multiplier,
                        length=length,
                        odd_steps=odd_steps,
                        denominator=denominator,
                        pressure=row_pressure(denominator, offsets),
                        eligible_offsets=offsets,
                    )
                )
    return tuple(
        sorted(
            rows,
            key=lambda row: (
                -row.pressure,
                abs(row.denominator),
                row.multiplier,
                row.length,
                row.odd_steps,
            ),
        )
    )


def random_fixed_row_word(length: int, odd_steps: int, rng: random.Random) -> tuple[int, ...]:
    """Return a random word of fixed length and one-count."""
    positions = set(rng.sample(range(length), odd_steps))
    return tuple(1 if index in positions else 0 for index in range(length))


def cyclic_numerator_mod(
    word: tuple[int, ...],
    *,
    multiplier: int,
    modulus: int,
) -> int:
    """Return cyclic numerator modulo ``modulus`` without building the full integer."""
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    denominator = 1 % modulus
    remaining_odd_steps = sum(word)
    total = 0
    for bit in word:
        if bit:
            remaining_odd_steps -= 1
            total += denominator * pow(multiplier, remaining_odd_steps, modulus)
            total %= modulus
        denominator = (2 * denominator) % modulus
    return total


def sign_kind(values: tuple[int, ...]) -> str:
    """Return the coordinate sign kind."""
    if all(value > 0 for value in values):
        return "positive"
    if all(value < 0 for value in values):
        return "negative"
    if all(value == 0 for value in values):
        return "zero"
    return "mixed"


def parity_correct(values: tuple[int, ...], word: tuple[int, ...]) -> bool:
    """Return whether integral coordinates match the proposed parity word."""
    return all(value % 2 == bit for value, bit in zip(values, word, strict=True))


def signed_offset_for_denominator(denominator: int, q_abs: int) -> int:
    """Return the signed offset that gives a positive fixed point when possible."""
    return q_abs if denominator > 0 else -q_abs


def q_abs_for_word(word: tuple[int, ...], row: CandidateRow) -> tuple[int, int]:
    """Return ``(q_abs, absorbed)`` for a word in a fixed row."""
    d_abs = abs(row.denominator)
    rho_mod = cyclic_numerator_mod(word, multiplier=row.multiplier, modulus=d_abs)
    absorbed = gcd(d_abs, rho_mod)
    return d_abs // absorbed, absorbed


def maybe_hit(
    word: tuple[int, ...],
    row: CandidateRow,
    *,
    max_offset: int,
    cycle_sign: str,
    q_abs: int | None = None,
    absorbed: int | None = None,
) -> LowQHit | None:
    """Return a verified hit if the row word closes at small offset."""
    if q_abs is None or absorbed is None:
        q_abs, absorbed = q_abs_for_word(word, row)
    if q_abs > max_offset or q_abs % 2 == 0:
        return None

    signed_offset = signed_offset_for_denominator(row.denominator, q_abs)
    coordinates = cycle_coordinate_vector(
        word,
        multiplier=row.multiplier,
        offset=signed_offset,
    )
    if any(value.denominator != 1 for value in coordinates):
        return None

    integer_coordinates = tuple(int(value) for value in coordinates)
    if not parity_correct(integer_coordinates, word):
        return None

    sign = sign_kind(integer_coordinates)
    if cycle_sign != "any" and sign != cycle_sign:
        return None

    return LowQHit(
        multiplier=row.multiplier,
        offset=signed_offset,
        length=row.length,
        odd_steps=row.odd_steps,
        word=word,
        denominator=row.denominator,
        absorbed=absorbed,
        sign=sign,
        coordinates=integer_coordinates,
    )


def keep_hit(
    heap: list[tuple[int, int, int, int, str, LowQHit]],
    hit: LowQHit,
    top: int,
    seen: set[tuple[int, int, int, int, tuple[int, ...]]],
) -> None:
    """Keep the longest, lowest-offset hits in a bounded heap."""
    dedupe_key = (
        hit.multiplier,
        hit.offset,
        hit.length,
        hit.odd_steps,
        canonical_rotation(hit.word),
    )
    if dedupe_key in seen:
        return
    seen.add(dedupe_key)
    key = (hit.length, -abs(hit.offset), hit.multiplier, hit.offset, compact_word(hit.word))
    item = (*key, hit)
    if len(heap) < top:
        heapq.heappush(heap, item)
    elif key > heap[0][:5]:
        heapq.heapreplace(heap, item)


def exact_probe_row(
    row: CandidateRow,
    *,
    max_offset: int,
    cycle_sign: str,
    top: int,
    heap: list[tuple[int, int, int, int, str, LowQHit]],
    seen: set[tuple[int, int, int, int, tuple[int, ...]]],
) -> RowScanStats:
    """Exhaustively scan primitive necklaces in one row."""
    tested = 0
    hits = 0
    min_q_abs: int | None = None
    sum_log2_q_abs = 0.0
    min_hit_q_abs: int | None = None
    for word in binary_necklaces(row.length):
        if sum(word) != row.odd_steps or not is_primitive_word(word):
            continue
        tested += 1
        q_abs, absorbed = q_abs_for_word(word, row)
        min_q_abs = q_abs if min_q_abs is None else min(min_q_abs, q_abs)
        sum_log2_q_abs += log2(q_abs)
        hit = maybe_hit(
            word,
            row,
            max_offset=max_offset,
            cycle_sign=cycle_sign,
            q_abs=q_abs,
            absorbed=absorbed,
        )
        if hit is None:
            continue
        hits += 1
        min_hit_q_abs = q_abs if min_hit_q_abs is None else min(min_hit_q_abs, q_abs)
        keep_hit(heap, hit, top, seen)
    return RowScanStats(
        row=row,
        mode="exact",
        tested=tested,
        hits=hits,
        min_q_abs=min_q_abs,
        mean_log2_q_abs=sum_log2_q_abs / tested if tested else None,
        min_hit_q_abs=min_hit_q_abs,
    )


def random_probe_row(
    row: CandidateRow,
    *,
    samples: int,
    rng: random.Random,
    max_offset: int,
    cycle_sign: str,
    top: int,
    heap: list[tuple[int, int, int, int, str, LowQHit]],
    seen: set[tuple[int, int, int, int, tuple[int, ...]]],
) -> RowScanStats:
    """Randomly sample primitive fixed-row words."""
    tested = 0
    hits = 0
    min_q_abs: int | None = None
    sum_log2_q_abs = 0.0
    min_hit_q_abs: int | None = None
    for _ in range(samples):
        word = random_fixed_row_word(row.length, row.odd_steps, rng)
        if not is_primitive_word(word):
            continue
        tested += 1
        q_abs, absorbed = q_abs_for_word(word, row)
        min_q_abs = q_abs if min_q_abs is None else min(min_q_abs, q_abs)
        sum_log2_q_abs += log2(q_abs)
        hit = maybe_hit(
            word,
            row,
            max_offset=max_offset,
            cycle_sign=cycle_sign,
            q_abs=q_abs,
            absorbed=absorbed,
        )
        if hit is None:
            continue
        hits += 1
        min_hit_q_abs = q_abs if min_hit_q_abs is None else min(min_hit_q_abs, q_abs)
        keep_hit(heap, hit, top, seen)
    return RowScanStats(
        row=row,
        mode="random",
        tested=tested,
        hits=hits,
        min_q_abs=min_q_abs,
        mean_log2_q_abs=sum_log2_q_abs / tested if tested else None,
        min_hit_q_abs=min_hit_q_abs,
    )


def print_rows(rows: tuple[CandidateRow, ...], *, limit: int) -> None:
    """Print the highest-pressure rows."""
    print("## Highest-Pressure Rows\n")
    print("| rank | m | n | u | D | log2 | offsets | pressure |")
    print("|---:|---:|---:|---:|---:|---:|---|---:|")
    for rank, row in enumerate(rows[:limit], start=1):
        print(
            f"| {rank} | {row.multiplier} | {row.length} | {row.odd_steps} | "
            f"{row.denominator} | {log2(abs(row.denominator)):.2f} | "
            f"`{row.eligible_offsets}` | {row.pressure:.3e} |"
        )
    print()


def print_hits(heap: list[tuple[int, int, int, int, str, LowQHit]]) -> None:
    """Print retained hits."""
    print("## Top Verified Hits\n")
    print("| rank | m | q | n | u | sign | min/max x | word |")
    print("|---:|---:|---:|---:|---:|---|---|---|")
    hits = [item[-1] for item in sorted(heap, reverse=True)]
    for rank, hit in enumerate(hits, start=1):
        word = compact_word(hit.word)
        if len(word) > 96:
            word = word[:96] + "..."
        print(
            f"| {rank} | {hit.multiplier} | {hit.offset} | {hit.length} | "
            f"{hit.odd_steps} | {hit.sign} | "
            f"{min(hit.coordinates)}/{max(hit.coordinates)} | `{word}` |"
        )
    print()


def q_text(value: int | None) -> str:
    """Return table text for an optional q value."""
    return "-" if value is None else str(value)


def log_text(value: float | None) -> str:
    """Return table text for an optional log value."""
    return "-" if value is None else f"{value:.2f}"


def multiplier_bound_text(args: argparse.Namespace) -> str:
    """Return a compact multiplier-bound description."""
    if args.multiplier:
        return f"m in {tuple(args.multiplier)}"
    return f"m<={args.max_multiplier}"


def print_row_scan_stats(stats: list[RowScanStats], *, top: int) -> None:
    """Print support statistics for the strongest scanned rows."""
    if not stats:
        return

    print("## Row Scan Support Stats\n")
    print(
        "| rank | m | n | u | mode | tested | hits | min hit q | "
        "min sampled q | avg log2 sampled q | pressure |"
    )
    print("|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|")
    hit_rows = sorted(
        (item for item in stats if item.hits),
        key=lambda item: (
            -item.row.length,
            item.min_hit_q_abs if item.min_hit_q_abs is not None else 10**100,
            -item.hits,
            item.row.multiplier,
        ),
    )
    low_q_rows = sorted(
        stats,
        key=lambda item: (
            item.min_q_abs if item.min_q_abs is not None else 10**100,
            item.mean_log2_q_abs if item.mean_log2_q_abs is not None else float("inf"),
            -item.row.length,
        ),
    )
    ordered: list[RowScanStats] = []
    seen_rows: set[tuple[int, int, int]] = set()
    for item in [*hit_rows, *low_q_rows]:
        key = (item.row.multiplier, item.row.length, item.row.odd_steps)
        if key in seen_rows:
            continue
        seen_rows.add(key)
        ordered.append(item)
        if len(ordered) >= top:
            break

    for rank, item in enumerate(ordered, start=1):
        row = item.row
        print(
            f"| {rank} | {row.multiplier} | {row.length} | {row.odd_steps} | "
            f"{item.mode} | {item.tested} | {item.hits} | "
            f"{q_text(item.min_hit_q_abs)} | {q_text(item.min_q_abs)} | "
            f"{log_text(item.mean_log2_q_abs)} | {row.pressure:.3e} |"
        )
    print()


def print_latin_hint(*, depth: int, max_multiplier: int, max_offset: int, top: int) -> None:
    """Print low-q entries from the Latin affine-ordering table."""
    records = [
        record
        for record in latin_records(depth)
        if record.multiplier <= max_multiplier and abs(record.offset) <= max_offset
    ]
    records.sort(key=lambda record: (record.q0, record.multiplier, record.offset, record.word))
    print(f"## Latin Prefix Diagnostic, depth={depth}\n")
    print("| rank | q0 | m | k | u | word |")
    print("|---:|---:|---:|---:|---:|---|")
    for rank, record in enumerate(records[:top], start=1):
        print(
            f"| {rank} | {record.q0} | {record.multiplier} | {record.offset} | "
            f"{record.exponent} | `{compact_word(record.word)}` |"
        )
    print()
    print(
        "Latin diagnostic read: this is a short-prefix parameter table, not a "
        "length-100 cycle search. Low `q0` entries mark regular finite islands "
        "worth seeding or comparing against random rows."
    )
    print()


def run_probe(args: argparse.Namespace) -> None:
    """Run the row-guided probe and print a Markdown report."""
    start = perf_counter()
    rows = build_candidate_rows(
        max_multiplier=args.max_multiplier,
        multipliers=tuple(args.multiplier) if args.multiplier else None,
        max_length=args.max_length,
        max_offset=args.max_offset,
        min_length=args.min_length,
        offset_sign=args.offset_sign,
    )
    selected_rows = rows[: args.rows]
    rng = random.Random(args.seed)
    heap: list[tuple[int, int, int, int, str, LowQHit]] = []
    seen: set[tuple[int, int, int, int, tuple[int, ...]]] = set()
    row_stats: list[RowScanStats] = []
    tested = 0
    hits = 0

    print("# Low-q mx+q Random Probe\n")
    print(
        f"- row candidates: `{len(rows)}`; sampled rows: `{len(selected_rows)}`\n"
        f"- bounds: `{multiplier_bound_text(args)}`, `n<={args.max_length}`, "
        f"`q<={args.max_offset}`, `min_length={args.min_length}`\n"
        f"- mode: `offset_sign={args.offset_sign}`, `cycle_sign={args.cycle_sign}`\n"
        f"- samples per row: `{args.samples_per_row}`, seed: `{args.seed}`"
    )
    print()

    print_rows(selected_rows, limit=args.show_rows)

    for row_index, row in enumerate(selected_rows, start=1):
        row_start = perf_counter()
        if args.exact_max_length and row.length <= args.exact_max_length:
            stats = exact_probe_row(
                row,
                max_offset=args.max_offset,
                cycle_sign=args.cycle_sign,
                top=args.top,
                heap=heap,
                seen=seen,
            )
        else:
            stats = random_probe_row(
                row,
                samples=args.samples_per_row,
                rng=rng,
                max_offset=args.max_offset,
                cycle_sign=args.cycle_sign,
                top=args.top,
                heap=heap,
                seen=seen,
            )
        row_stats.append(stats)
        tested += stats.tested
        hits += stats.hits
        if args.progress and (stats.hits or row_index % args.progress == 0):
            print(
                f"row {row_index}/{len(selected_rows)} {stats.mode} "
                f"m={row.multiplier} n={row.length} u={row.odd_steps} "
                f"tested={stats.tested} hits={stats.hits} "
                f"min_q={q_text(stats.min_q_abs)} "
                f"avg_log2_q={log_text(stats.mean_log2_q_abs)} "
                f"time={perf_counter() - row_start:.3f}s"
            )

    print()
    print(f"tested primitive words: `{tested}`")
    print(f"verified hits: `{hits}`")
    print(f"elapsed seconds: `{perf_counter() - start:.3f}`")
    print()
    print_hits(heap)
    print_row_scan_stats(row_stats, top=args.row_stats_top)

    if args.latin_depth:
        print_latin_hint(
            depth=args.latin_depth,
            max_multiplier=args.max_multiplier,
            max_offset=args.max_offset,
            top=args.top,
        )


def main() -> None:
    """Run the command-line interface."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-multiplier", type=int, default=99)
    parser.add_argument("--multiplier", action="append", type=int)
    parser.add_argument("--max-length", type=int, default=99)
    parser.add_argument("--min-length", type=int, default=12)
    parser.add_argument("--max-offset", type=int, default=25)
    parser.add_argument("--rows", type=int, default=200)
    parser.add_argument("--samples-per-row", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=20260604)
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--show-rows", type=int, default=20)
    parser.add_argument("--row-stats-top", type=int, default=20)
    parser.add_argument("--progress", type=int, default=25)
    parser.add_argument("--exact-max-length", type=int, default=18)
    parser.add_argument("--latin-depth", type=int, default=0)
    parser.add_argument(
        "--offset-sign",
        choices=["positive", "negative", "any"],
        default="positive",
    )
    parser.add_argument(
        "--cycle-sign",
        choices=["positive", "negative", "zero", "mixed", "any"],
        default="positive",
    )
    args = parser.parse_args()

    if args.max_multiplier < 3 or args.max_multiplier % 2 == 0:
        raise SystemExit("--max-multiplier must be an odd integer >= 3")
    if args.multiplier and any(
        multiplier <= 0 or multiplier % 2 == 0 for multiplier in args.multiplier
    ):
        raise SystemExit("--multiplier values must be positive odd integers")
    if args.max_length <= 0:
        raise SystemExit("--max-length must be positive")
    if args.max_offset <= 0 or args.max_offset % 2 == 0:
        raise SystemExit("--max-offset must be a positive odd integer")
    if args.rows <= 0:
        raise SystemExit("--rows must be positive")
    if args.samples_per_row < 0:
        raise SystemExit("--samples-per-row must be nonnegative")
    run_probe(args)


if __name__ == "__main__":
    main()
