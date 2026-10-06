"""Probe Latin-square-like affine branch ordering without SymPy."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from math import gcd, log2
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cycle_denominator, cyclic_numerator


@dataclass(frozen=True)
class Branch:
    """One branch in the symbolic power-coset expansion, numerically evaluated."""

    exponent: int
    affine_constant: Fraction
    literal_integer: int | None
    word: tuple[int, ...]


@dataclass(frozen=True)
class LatinRecord:
    """One selected integral branch from the Latin affine-ordering table."""

    row: int
    column: int
    multiplier: int
    offset: int
    branch_index: int
    exponent: int
    word: tuple[int, ...]
    denominator: int
    rho: int
    q0: int
    absorbed: int


@dataclass(frozen=True)
class DiagonalSummary:
    """Summary for one cyclic table diagonal."""

    diagonal: int
    count: int
    distinct_branches: int
    relation_v2: int | None
    suffix_seed: int
    suffix_seed_v2: int | None
    q0_one_count: int
    log2_q0_min: float
    log2_q0_median: float
    log2_q0_max: float


def split_branch(branch: Branch, multiplier: int) -> tuple[Branch, Branch]:
    """Return the left/right symbolic split for one evaluated branch."""
    left = branch
    if branch.literal_integer is not None and branch.exponent == 0:
        right = Branch(
            exponent=branch.exponent,
            affine_constant=branch.affine_constant + 1,
            literal_integer=branch.literal_integer + 1,
            word=branch.word,
        )
    else:
        right = Branch(
            exponent=branch.exponent,
            affine_constant=branch.affine_constant + multiplier**branch.exponent,
            literal_integer=None,
            word=branch.word,
        )
    return left, right


def affine_successors(branch: Branch, multiplier: int, offset: int) -> tuple[Branch, ...]:
    """Return symbolic affine successors, preserving branch-order convention."""
    if branch.literal_integer is not None:
        if branch.literal_integer % 2 == 0:
            return (
                Branch(
                    exponent=branch.exponent,
                    affine_constant=branch.affine_constant / 2,
                    literal_integer=branch.literal_integer // 2,
                    word=branch.word + (0,),
                ),
            )
        return (
            Branch(
                exponent=branch.exponent + 1,
                affine_constant=(multiplier * branch.affine_constant + offset) / 2,
                literal_integer=None,
                word=branch.word + (1,),
            ),
        )

    return (
        Branch(
            exponent=branch.exponent,
            affine_constant=branch.affine_constant / 2,
            literal_integer=None,
            word=branch.word + (0,),
        ),
        Branch(
            exponent=branch.exponent + 1,
            affine_constant=(multiplier * branch.affine_constant + offset) / 2,
            literal_integer=None,
            word=branch.word + (1,),
        ),
    )


def evaluated_branch_table(multiplier: int, offset: int, depth: int) -> list[list[Branch]]:
    """Return evaluated branch lists for every position at ``depth``."""
    if depth < 0:
        raise ValueError("depth must be nonnegative")
    if multiplier <= 0 or multiplier % 2 == 0:
        raise ValueError("multiplier must be a positive odd integer")
    if offset % 2 == 0:
        raise ValueError("offset must be odd")

    current = [[Branch(0, Fraction(0), 0, ())]]
    for _ in range(depth):
        left: list[list[Branch]] = []
        right: list[list[Branch]] = []
        for branches in current:
            left_branches: list[Branch] = []
            right_branches: list[Branch] = []
            for branch in branches:
                left_branch, right_branch = split_branch(branch, multiplier)
                left_branches.append(left_branch)
                right_branches.append(right_branch)
            left.append(left_branches)
            right.append(right_branches)

        current = []
        for branches in left + right:
            successors: list[Branch] = []
            for branch in branches:
                successors.extend(affine_successors(branch, multiplier, offset))
            current.append(successors)
    return current


def first_integral_branch(branches: Iterable[Branch]) -> tuple[int, Branch]:
    """Return the first branch with an integral affine constant."""
    for index, branch in enumerate(branches):
        if branch.affine_constant.denominator == 1:
            return index, branch
    raise ValueError("no integral branch found")


def accelerated_parity_word(
    start: int,
    *,
    multiplier: int,
    offset: int,
    length: int,
) -> tuple[int, ...]:
    """Return the concrete parity word generated from ``start``."""
    if length < 0:
        raise ValueError("length must be nonnegative")
    if multiplier <= 0 or multiplier % 2 == 0:
        raise ValueError("multiplier must be a positive odd integer")
    if offset % 2 == 0:
        raise ValueError("offset must be odd")

    value = start
    bits: list[int] = []
    for _ in range(length):
        bit = value % 2
        bits.append(bit)
        value = (multiplier * value + offset) // 2 if bit else value // 2
    return tuple(bits)


def branch_index_for_word(word: tuple[int, ...]) -> int:
    """Return the branch index for a leading-one word in the all-ones-position table."""
    if not word or word[0] != 1:
        raise ValueError("word must be a nonempty leading-one parity word")
    if any(bit not in {0, 1} for bit in word):
        raise ValueError("word must contain only 0 and 1 values")
    return int(compact_word(word[1:]) or "0", 2)


def selected_branch_direct(
    *,
    multiplier: int,
    offset: int,
    depth: int,
    target_position: int,
) -> tuple[int, Branch]:
    """Return the selected branch by directly iterating the target residue."""
    word = accelerated_parity_word(
        target_position,
        multiplier=multiplier,
        offset=offset,
        length=depth,
    )
    branch = Branch(
        exponent=sum(word),
        affine_constant=Fraction(0),
        literal_integer=None,
        word=word,
    )
    return branch_index_for_word(word), branch


def latin_records(
    depth: int,
    *,
    target_position: int | None = None,
    direct: bool = True,
) -> tuple[LatinRecord, ...]:
    """Return records for the odd ``offset`` by odd ``multiplier`` Latin table."""
    if depth <= 0:
        raise ValueError("depth must be positive")
    size = 2**depth
    position = size - 1 if target_position is None else target_position
    if not 0 <= position < size:
        raise ValueError("target_position must be in [0, 2**depth)")
    if direct and position != size - 1:
        raise ValueError(
            "direct table generation is currently only supported for target 2**depth - 1"
        )

    records: list[LatinRecord] = []
    odd_values = tuple(range(1, size + 1, 2))
    for row, offset in enumerate(odd_values):
        for column, multiplier in enumerate(odd_values):
            if direct:
                branch_index, branch = selected_branch_direct(
                    multiplier=multiplier,
                    offset=offset,
                    depth=depth,
                    target_position=position,
                )
            else:
                branches = evaluated_branch_table(multiplier, offset, depth)[position]
                branch_index, branch = first_integral_branch(branches)
            denominator = cycle_denominator(branch.word, multiplier=multiplier)
            rho = cyclic_numerator(branch.word, multiplier=multiplier)
            absorbed = gcd(abs(denominator), rho)
            q0 = abs(denominator) // absorbed
            records.append(
                LatinRecord(
                    row=row,
                    column=column,
                    multiplier=multiplier,
                    offset=offset,
                    branch_index=branch_index,
                    exponent=branch.exponent,
                    word=branch.word,
                    denominator=denominator,
                    rho=rho,
                    q0=q0,
                    absorbed=absorbed,
                )
            )
    return tuple(records)


def two_adic_valuation(value: int) -> int | None:
    """Return the exponent of 2 dividing ``value``; return ``None`` for zero."""
    if value == 0:
        return None
    value = abs(value)
    exponent = 0
    while value % 2 == 0:
        exponent += 1
        value //= 2
    return exponent


def branch_index_matrix(records: Iterable[LatinRecord]) -> list[list[int]]:
    """Return a dense branch-index matrix from row/column records."""
    records = tuple(records)
    if not records:
        return []
    row_count = max(record.row for record in records) + 1
    column_count = max(record.column for record in records) + 1
    matrix = [[0 for _ in range(column_count)] for _ in range(row_count)]
    for record in records:
        matrix[record.row][record.column] = record.branch_index
    return matrix


def is_latin(matrix: list[list[int]]) -> tuple[bool, bool]:
    """Return ``(rows_are_latin, columns_are_latin)`` for a square matrix."""
    if not matrix:
        return False, False
    size = len(matrix)
    expected = list(range(size))
    rows = all(sorted(row) == expected for row in matrix)
    columns = all(
        sorted(matrix[row][column] for row in range(size)) == expected
        for column in range(size)
    )
    return rows, columns


def compact_word(word: tuple[int, ...]) -> str:
    """Return a compact bit-string."""
    return "".join(str(bit) for bit in word)


def range_text(values: Iterable[float], *, digits: int = 3) -> str:
    """Return min/median/max text."""
    ordered = sorted(values)
    if not ordered:
        return "-"
    return f"{ordered[0]:.{digits}f}/{median(ordered):.{digits}f}/{ordered[-1]:.{digits}f}"


def diagonal_summaries(records: Iterable[LatinRecord]) -> tuple[DiagonalSummary, ...]:
    """Return summaries grouped by cyclic row/column diagonal."""
    records = tuple(records)
    if not records:
        return ()
    size = max(max(record.row, record.column) for record in records) + 1
    by_diag: dict[int, list[LatinRecord]] = defaultdict(list)
    for record in records:
        by_diag[(record.column - record.row) % size].append(record)

    summaries: list[DiagonalSummary] = []
    for diagonal in range(size):
        group = by_diag[diagonal]
        log_q0_values = sorted(log2(record.q0) for record in group)
        suffix_modulus = size
        suffix_seed = (-diagonal) % suffix_modulus
        summaries.append(
            DiagonalSummary(
                diagonal=diagonal,
                count=len(group),
                distinct_branches=len({record.branch_index for record in group}),
                relation_v2=two_adic_valuation(2 * diagonal),
                suffix_seed=suffix_seed,
                suffix_seed_v2=two_adic_valuation(suffix_seed),
                q0_one_count=sum(record.q0 == 1 for record in group),
                log2_q0_min=log_q0_values[0],
                log2_q0_median=median(log_q0_values),
                log2_q0_max=log_q0_values[-1],
            )
        )
    return tuple(summaries)


def suffix_variation_classes(records: Iterable[LatinRecord]) -> dict[str, int]:
    """Classify diagonals by suffix variation count."""
    summaries = diagonal_summaries(records)
    if not summaries:
        return {"constant": 0, "low_rank": 0, "full": 0}
    size = summaries[0].count
    full_count = max(1, size // 4)
    result = {"constant": 0, "low_rank": 0, "full": 0}
    for summary in summaries:
        if summary.distinct_branches == 1:
            result["constant"] += 1
        elif summary.distinct_branches == full_count:
            result["full"] += 1
        else:
            result["low_rank"] += 1
    return result


def print_report(records: tuple[LatinRecord, ...], *, top: int) -> None:
    """Print a compact Markdown report."""
    matrix = branch_index_matrix(records)
    row_latin, column_latin = is_latin(matrix)
    size = len(matrix)
    print("# Latin Affine Ordering Probe\n")
    print(f"- matrix: `{size} x {size}`")
    print(f"- Latin rows: `{row_latin}`")
    print(f"- Latin columns: `{column_latin}`")
    print(f"- first row: `{matrix[0] if matrix else []}`")
    exponent_histogram = dict(sorted(Counter(record.exponent for record in records).items()))
    q0_range = range_text((log2(record.q0) for record in records), digits=2)
    print(f"- exponent histogram: `{exponent_histogram}`")
    print(f"- log2 q0 min/median/max: `{q0_range}`")
    print()

    summaries = diagonal_summaries(records)
    variation_histogram = dict(
        sorted(Counter(summary.distinct_branches for summary in summaries).items())
    )
    variation_classes = suffix_variation_classes(records)
    full_count = max(1, size // 4)
    print("## Suffix Variation Summary")
    print()
    print(f"- full variation count: `{full_count}`")
    print(f"- class counts: `{variation_classes}`")
    print(f"- distinct-branch histogram: `{variation_histogram}`")
    print()

    print("## Cyclic Diagonal Summary")
    print()
    print(
        "| diag | count | v2(m-k) | suffix seed | v2(seed) | "
        "branch values | log2 q0 min/med/max | q0=1 |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        relation = "inf" if summary.relation_v2 is None else str(summary.relation_v2)
        seed_relation = (
            "inf" if summary.suffix_seed_v2 is None else str(summary.suffix_seed_v2)
        )
        q0_range = (
            f"{summary.log2_q0_min:.2f}/"
            f"{summary.log2_q0_median:.2f}/"
            f"{summary.log2_q0_max:.2f}"
        )
        print(
            f"| {summary.diagonal} | {summary.count} | {relation} | "
            f"{summary.suffix_seed} | {seed_relation} | {summary.distinct_branches} | "
            f"{q0_range} | {summary.q0_one_count} |"
        )

    by_relation: dict[int | None, list[DiagonalSummary]] = defaultdict(list)
    for summary in summaries:
        by_relation[summary.relation_v2].append(summary)

    print()
    print("## Valuation Group Summary")
    print()
    print("| v2(m-k) | diagonals | branch values min/med/max | log2 q0 med min/max |")
    print("|---:|---:|---:|---:|")
    relation_keys = sorted(key for key in by_relation if key is not None)
    for relation in [None, *relation_keys]:
        group = by_relation[relation]
        branch_counts = sorted(summary.distinct_branches for summary in group)
        q0_medians = sorted(summary.log2_q0_median for summary in group)
        relation_text = "inf" if relation is None else str(relation)
        print(
            f"| {relation_text} | {len(group)} | "
            f"{branch_counts[0]}/{median(branch_counts):.1f}/{branch_counts[-1]} | "
            f"{q0_medians[0]:.2f}/{q0_medians[-1]:.2f} |"
        )

    print()
    print("## Lowest q0 Records")
    print()
    print("| rank | q0 | log2 q0 | m | k | row,col | branch | exp | word | D | rho | absorbed |")
    print("|---:|---:|---:|---:|---:|---|---:|---:|---|---:|---:|---:|")
    for rank, record in enumerate(
        sorted(records, key=lambda item: (item.q0, item.multiplier, item.offset, item.word))[:top],
        start=1,
    ):
        print(
            f"| {rank} | {record.q0} | {log2(record.q0):.2f} | "
            f"{record.multiplier} | {record.offset} | ({record.row},{record.column}) | "
            f"{record.branch_index} | {record.exponent} | `{compact_word(record.word)}` | "
            f"{record.denominator} | {record.rho} | {record.absorbed} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Probe Latin-square-like symbolic affine branch ordering without SymPy."
    )
    parser.add_argument("--depth", type=int, default=5)
    parser.add_argument("--target-position", type=int)
    parser.add_argument("--top", type=int, default=12)
    args = parser.parse_args()

    records = latin_records(args.depth, target_position=args.target_position)
    print_report(records, top=args.top)


if __name__ == "__main__":
    main()
