"""Analysis helpers for cyclic parity-vector minimax computations.

These functions build on the scalar helpers in collatz.cycles and return
structured results (dataclasses, DataFrames) suitable for notebook exploration.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Iterable

import pandas as pd

from collatz.cycles import (
    a_run_lengths_between_b_blocks,
    ab_pattern_to_parity,
    all_block_patterns,
    all_words_with_u,
    boundary_run_pairs,
    canonical_block_pattern,
    canonical_parity_vector,
    cycle_coordinate_vector,
    cycle_denominator,
    has_consecutive_zeros,
    local_context,
    max_boundary_indices,
    max_one_count_positive_denom,
    max_one_run_length,
    min_boundary_indices,
    one_count,
    rho_vector,
    rotate_parity_vector,
    swap_bits,
    uniform_ab_parity_vector,
)


def as_word(seq) -> str:
    return "".join(str(int(x)) for x in seq)


def sign_regime(n: int, u: int) -> str:
    d = 2**n - 3**u
    if d > 0:
        return "positive"
    if d < 0:
        return "negative"
    return "zero"


def structural_class(seq) -> str:
    """Classify a parity necklace by the first structural obstruction seen."""
    b = canonical_parity_vector(seq)
    if has_consecutive_zeros(b):
        return "has_00"
    if max_one_run_length(b) >= 3:
        return "long_one_run"
    return "ab_admissible"


def is_ab_candidate(seq) -> bool:
    """Return whether a necklace is the balanced AB candidate for its `(n, u)`."""
    b = canonical_parity_vector(seq)
    try:
        candidate = uniform_ab_parity_vector(len(b), one_count(b))
    except ValueError:
        return False
    return b == canonical_parity_vector(candidate)


def distinguished_rotations(seq) -> dict[str, tuple[int, ...]]:
    """Return canonical, min-first, and max-first rotations of one necklace."""
    b = canonical_parity_vector(seq)
    rep = extrema_report(b)
    return {
        "canonical": b,
        "min_first": rotate_parity_vector(b, rep.argmin_x),
        "max_first": rotate_parity_vector(b, rep.argmax_x),
    }


def boundary_height_frame(seq) -> pd.DataFrame:
    """Return boundary-indexed rho/x values for one canonical necklace."""
    b = canonical_parity_vector(seq)
    rhos = rho_vector(b)
    xs = cycle_coordinate_vector(b)
    min_indices = set(min_boundary_indices(b))
    max_indices = set(max_boundary_indices(b))
    rows = []
    for index in range(len(b)):
        boundary = f"{b[index - 1]}{b[index]}"
        if index not in min_indices and index not in max_indices:
            continue
        rows.append({
            "index": index,
            "boundary": boundary,
            "rho": rhos[index],
            "x": xs[index],
            "x_float": float(xs[index]),
            "is_global_min": xs[index] == min(xs),
            "is_global_max": xs[index] == max(xs),
        })
    return pd.DataFrame(rows)


def boundary_summary(seq) -> dict[str, object]:
    """Summarize rho heights on the admissible min/max boundaries."""
    b = canonical_parity_vector(seq)
    frame = boundary_height_frame(b)
    min_rows = frame[frame["boundary"] == "01"]
    max_rows = frame[frame["boundary"] == "10"]
    return {
        "canonical": as_word(b),
        "n_min_boundaries": len(min_rows),
        "n_max_boundaries": len(max_rows),
        "min_boundary_floor": int(min_rows["rho"].min()),
        "min_boundary_ceiling": int(min_rows["rho"].max()),
        "min_boundary_spread": int(min_rows["rho"].max() - min_rows["rho"].min()),
        "max_boundary_floor": int(max_rows["rho"].min()),
        "max_boundary_ceiling": int(max_rows["rho"].max()),
        "max_boundary_spread": int(max_rows["rho"].max() - max_rows["rho"].min()),
    }


def boundary_transition_frame(seq) -> pd.DataFrame:
    """Return affine transition data from each `01` boundary to the next."""
    b = canonical_parity_vector(seq)
    starts = min_boundary_indices(b)
    pairs = boundary_run_pairs(b)
    xs = cycle_coordinate_vector(b)
    rows = []
    for position, (start, (one_run, zero_run)) in enumerate(zip(starts, pairs, strict=True)):
        next_start = starts[(position + 1) % len(starts)]
        predicted_next = Fraction(
            3**one_run * xs[start] + (3**one_run - 2**one_run),
            2 ** (one_run + zero_run),
        )
        rows.append({
            "start": start,
            "next_start": next_start,
            "one_run": one_run,
            "zero_run": zero_run,
            "multiplier": Fraction(3**one_run, 2 ** (one_run + zero_run)),
            "offset": Fraction(3**one_run - 2**one_run, 2 ** (one_run + zero_run)),
            "x_start": xs[start],
            "x_next": xs[next_start],
            "predicted_next": predicted_next,
            "transition_ok": predicted_next == xs[next_start],
        })
    return pd.DataFrame(rows)


def compose_affine_maps(maps: Iterable[tuple[Fraction, Fraction]]) -> tuple[Fraction, Fraction]:
    """Compose maps `x -> a*x + b` in iteration order."""
    coefficient = Fraction(1)
    offset = Fraction(0)
    for multiplier, additive in maps:
        coefficient, offset = multiplier * coefficient, multiplier * offset + additive
    return coefficient, offset


def block_transfer_map(block: str) -> tuple[Fraction, Fraction]:
    """Return the `01`-boundary transfer map for one `A` or `B` block."""
    if block == "A":
        return Fraction(3, 4), Fraction(1, 4)
    if block == "B":
        return Fraction(9, 8), Fraction(5, 8)
    raise ValueError("block must be A or B")


def block_boundary_values(block_pattern: str) -> tuple[Fraction, ...]:
    """Return closed-cycle boundary values for every rotation of an `A/B` pattern."""
    canonical = canonical_block_pattern(block_pattern)
    values = []
    for rotation in (canonical[index:] + canonical[:index] for index in range(len(canonical))):
        coefficient, offset = compose_affine_maps(block_transfer_map(block) for block in rotation)
        values.append(offset / (1 - coefficient))
    return tuple(values)


def block_pattern_frame(a_count: int, b_count: int) -> pd.DataFrame:
    """Return one row per canonical `A/B` necklace with fixed block counts."""
    seen: set[str] = set()
    rows = []
    for pattern in all_block_patterns(a_count, b_count):
        canonical = canonical_block_pattern(pattern)
        if canonical in seen:
            continue
        seen.add(canonical)
        parity = canonical_parity_vector(ab_pattern_to_parity(canonical))
        boundary_values = block_boundary_values(canonical)
        a_runs = a_run_lengths_between_b_blocks(canonical)
        rows.append({
            "block_pattern": canonical,
            "parity": as_word(parity),
            "a_runs_between_b": a_runs,
            "a_run_spread": max(a_runs) - min(a_runs) if a_runs else 0,
            "min_boundary_x": min(boundary_values),
            "max_boundary_x": max(boundary_values),
            "boundary_x_spread": max(boundary_values) - min(boundary_values),
            "min_rho": min(rho_vector(parity)),
        })
    return pd.DataFrame(rows).sort_values(["min_rho", "block_pattern"], ascending=[False, True])


def block_family_extrema_summary(a_count: int, b_count: int) -> dict[str, object]:
    """Summarize floor, ceiling, and range winners for one `A/B` family."""
    frame = block_pattern_frame(a_count, b_count)
    floor_winner = frame.sort_values(["min_boundary_x", "block_pattern"], ascending=[False, True]).iloc[0]
    ceiling_winner = frame.sort_values(["max_boundary_x", "block_pattern"]).iloc[0]
    range_winner = frame.sort_values(["boundary_x_spread", "block_pattern"]).iloc[0]
    return {
        "a_count": a_count,
        "b_count": b_count,
        "floor_winner": floor_winner["block_pattern"],
        "ceiling_winner": ceiling_winner["block_pattern"],
        "range_winner": range_winner["block_pattern"],
        "same_winner": (
            floor_winner["block_pattern"]
            == ceiling_winner["block_pattern"]
            == range_winner["block_pattern"]
        ),
        "winner_a_runs": floor_winner["a_runs_between_b"],
        "winner_gap_spread": floor_winner["a_run_spread"],
        "min_boundary_x": floor_winner["min_boundary_x"],
        "max_boundary_x": floor_winner["max_boundary_x"],
        "boundary_x_spread": floor_winner["boundary_x_spread"],
    }


def swap_adjacent_blocks(block_pattern: str, index: int) -> str:
    """Swap adjacent cyclic blocks at `index` and `index+1`."""
    canonical = canonical_block_pattern(block_pattern)
    chars = list(canonical)
    next_index = (index + 1) % len(chars)
    chars[index], chars[next_index] = chars[next_index], chars[index]
    return canonical_block_pattern("".join(chars))


def adjacent_exchange_constant(left: str, right: str) -> Fraction:
    """Return `left(right(x)) - right(left(x))` for two block maps."""
    left_a, left_b = block_transfer_map(left)
    right_a, right_b = block_transfer_map(right)
    return left_a * right_b + left_b - (right_a * left_b + right_b)


def block_exchange_frame(a_count: int, b_count: int) -> pd.DataFrame:
    """Return all distinct adjacent `AB <-> BA` exchanges in a block family."""
    base = block_pattern_frame(a_count, b_count)
    by_pattern = {row.block_pattern: row for row in base.itertuples()}
    rows = []
    for row in base.itertuples():
        pattern = row.block_pattern
        for index, left in enumerate(pattern):
            right = pattern[(index + 1) % len(pattern)]
            if left == right:
                continue
            swapped = swap_adjacent_blocks(pattern, index)
            target = by_pattern[swapped]
            rows.append({
                "from_pattern": pattern,
                "to_pattern": swapped,
                "index": index,
                "pair": left + right,
                "exchange_constant": adjacent_exchange_constant(left, right),
                "delta_min_rho": target.min_rho - row.min_rho,
                "delta_min_boundary_x": target.min_boundary_x - row.min_boundary_x,
            })
    return pd.DataFrame(rows).drop_duplicates()


def multiplicative_walk(block_pattern: str) -> tuple[Fraction, ...]:
    """Return cumulative multiplicative factors around an `A/B` block word."""
    canonical = canonical_block_pattern(block_pattern)
    factors = [Fraction(1)]
    for block in canonical:
        multiplier, _ = block_transfer_map(block)
        factors.append(factors[-1] * multiplier)
    return tuple(factors)


def rooted_block_pattern(block_pattern: str) -> str:
    """Rotate an `A/B` pattern to the boundary with the smallest affine value."""
    canonical = canonical_block_pattern(block_pattern)
    values = block_boundary_values(canonical)
    start = values.index(min(values))
    return canonical[start:] + canonical[:start]


def rooted_linear_log_walk(block_pattern: str) -> tuple[Fraction, ...]:
    """Return rooted cumulative linear factors from the lowest affine boundary."""
    rooted = rooted_block_pattern(block_pattern)
    factors = [Fraction(1)]
    for block in rooted:
        multiplier, _ = block_transfer_map(block)
        factors.append(factors[-1] * multiplier)
    return tuple(factors)


def rooted_b_prefix_counts(block_pattern: str) -> tuple[int, ...]:
    """Return cumulative B-counts in the trough-rooted block word."""
    rooted = rooted_block_pattern(block_pattern)
    counts = [0]
    for block in rooted:
        counts.append(counts[-1] + int(block == "B"))
    return tuple(counts)


def rooted_prefix_discrepancy(block_pattern: str) -> Fraction:
    """Return max absolute B-count discrepancy from uniform density."""
    rooted = rooted_block_pattern(block_pattern)
    total = len(rooted)
    b_total = rooted.count("B")
    counts = rooted_b_prefix_counts(rooted)
    return max(
        abs(Fraction(count, 1) - Fraction(index * b_total, total))
        for index, count in enumerate(counts)
    )


def rooted_prefix_maps(block_pattern: str) -> tuple[tuple[Fraction, Fraction], ...]:
    """Return affine prefix maps from the trough-rooted block word."""
    rooted = rooted_block_pattern(block_pattern)
    prefixes = [(Fraction(1), Fraction(0))]
    for block in rooted:
        prefixes.append(compose_affine_maps([*prefixes[-1:], block_transfer_map(block)]))
    return tuple(prefixes)


def rooted_prefix_terms(block_pattern: str) -> tuple[Fraction, ...]:
    """Return the contribution weights to the rooted closed-cycle numerator."""
    rooted = rooted_block_pattern(block_pattern)
    maps = [block_transfer_map(block) for block in rooted]
    terms = []
    suffix_multiplier = Fraction(1)
    for multiplier, offset in reversed(maps):
        terms.append(offset * suffix_multiplier)
        suffix_multiplier *= multiplier
    return tuple(reversed(terms))


def rooted_trough_formula(block_pattern: str) -> Fraction:
    """Return the trough value from the rooted affine numerator formula."""
    rooted = rooted_block_pattern(block_pattern)
    coefficient, _ = compose_affine_maps(block_transfer_map(block) for block in rooted)
    return sum(rooted_prefix_terms(rooted)) / (1 - coefficient)


def rooted_decluster_delta(prefix: str, gap: int, suffix: str) -> Fraction:
    """Return trough gain for one rooted de-clustering move."""
    if gap < 1:
        raise ValueError("gap must be at least 1")
    before = f"{prefix}BB{'A' * gap}{suffix}"
    after = f"{prefix}BAB{'A' * (gap - 1)}{suffix}"
    return rooted_trough_formula(after) - rooted_trough_formula(before)


def safe_decluster_moves(block_pattern: str) -> tuple[tuple[int, int, str], ...]:
    """Return cyclic `BB A^k` de-clustering moves with `k >= 2`."""
    rooted = rooted_block_pattern(block_pattern)
    n = len(rooted)
    moves = []
    for index in range(n):
        if rooted[index] != "B" or rooted[(index + 1) % n] != "B":
            continue
        gap = 0
        cursor = (index + 2) % n
        while rooted[cursor] == "A" and gap < n:
            gap += 1
            cursor = (cursor + 1) % n
        if gap >= 2:
            chars = list(rooted)
            chars[(index + 1) % n] = "A"
            chars[(index + 2) % n] = "B"
            moves.append((index, gap, canonical_block_pattern("".join(chars))))
    return tuple(moves)


def is_safe_decluster_residual(block_pattern: str) -> bool:
    """Return whether no sampled-safe `BB A^k`, `k >= 2`, move remains."""
    return not safe_decluster_moves(block_pattern)


# ── Extrema report ────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class ExtremaReport:
    word: str
    canonical: str
    n: int
    u: int
    denominator: int
    regime: str
    min_rho_val: int
    max_rho_val: int
    argmin_rho: int
    argmax_rho: int
    min_x: Fraction
    max_x: Fraction
    argmin_x: int
    argmax_x: int
    max_ones_run: int
    max_zeros_run: int
    min_context: str
    max_context: str


def _max_run(bits: tuple[int, ...], bit: int) -> int:
    n = len(bits)
    best = 0
    for start in range(n):
        if bits[start] == bit:
            run = 1
            while run < n and bits[(start + run) % n] == bit:
                run += 1
            best = max(best, run)
    return best


def extrema_report(seq) -> ExtremaReport:
    b = canonical_parity_vector(seq)
    rhos = rho_vector(b)
    xs = cycle_coordinate_vector(b)
    min_x = min(xs)
    max_x = max(xs)
    argmin_x = xs.index(min_x)
    argmax_x = xs.index(max_x)
    return ExtremaReport(
        word=as_word(b),
        canonical=as_word(canonical_parity_vector(b)),
        n=len(b),
        u=one_count(b),
        denominator=cycle_denominator(b),
        regime=sign_regime(len(b), one_count(b)),
        min_rho_val=min(rhos),
        max_rho_val=max(rhos),
        argmin_rho=list(rhos).index(min(rhos)),
        argmax_rho=list(rhos).index(max(rhos)),
        min_x=min_x,
        max_x=max_x,
        argmin_x=argmin_x,
        argmax_x=argmax_x,
        max_ones_run=_max_run(b, 1),
        max_zeros_run=_max_run(b, 0),
        min_context=local_context(b, argmin_x),
        max_context=local_context(b, argmax_x),
    )


def report_frame(sequences: Iterable) -> pd.DataFrame:
    rows = []
    seen: set = set()
    for seq in sequences:
        canonical = canonical_parity_vector(seq)
        if canonical in seen:
            continue
        seen.add(canonical)
        rep = extrema_report(canonical)
        rows.append({
            "canonical": rep.canonical,
            "n": rep.n,
            "u": rep.u,
            "denominator": rep.denominator,
            "regime": rep.regime,
            "min_rho": rep.min_rho_val,
            "max_rho": rep.max_rho_val,
            "argmin_x": rep.argmin_x,
            "argmax_x": rep.argmax_x,
            "min_x": str(rep.min_x),
            "max_x": str(rep.max_x),
            "max_ones_run": rep.max_ones_run,
            "max_zeros_run": rep.max_zeros_run,
            "min_context": rep.min_context,
            "max_context": rep.max_context,
        })
    return pd.DataFrame(rows)


# ── Swap-flip table ───────────────────────────────────────────────────────────


def swap_flip_table(seq, *, include_same_necklace: bool = False) -> pd.DataFrame:
    """Return a DataFrame of all u-preserving single-bit swaps from seq."""
    b = canonical_parity_vector(seq)
    base = extrema_report(b)
    rows = []
    seen = {b}
    ones = [i for i, bit in enumerate(b) if bit == 1]
    zeros = [i for i, bit in enumerate(b) if bit == 0]
    for i in ones:
        for j in zeros:
            candidate = canonical_parity_vector(swap_bits(b, i, j))
            same_necklace = candidate == b
            if same_necklace and not include_same_necklace:
                continue
            if candidate in seen:
                continue
            seen.add(candidate)
            rep = extrema_report(candidate)
            raw_swap = swap_bits(b, i, j)
            if has_consecutive_zeros(raw_swap):
                swap_class = "gap"
            elif max_one_run_length(candidate) >= 3:
                swap_class = "long_run"
            else:
                swap_class = "ab_imbalance"
            rows.append({
                "swap": f"{i}->{j}",
                "canonical": rep.canonical,
                "same_necklace": same_necklace,
                "swap_class": swap_class,
                "creates_00": has_consecutive_zeros(raw_swap),
                "max_one_run": max_one_run_length(candidate),
                "delta_min_rho": rep.min_rho_val - base.min_rho_val,
                "delta_min_x": rep.min_x - base.min_x,
                "argmin_x": rep.argmin_x,
                "min_context": rep.min_context,
                "max_context": rep.max_context,
                "max_zeros_run": rep.max_zeros_run,
            })
    return pd.DataFrame(rows).sort_values(["delta_min_rho", "canonical"])


# ── Exhaustive necklace search ────────────────────────────────────────────────


def exhaustive_minimax(n: int, u: int) -> pd.DataFrame:
    """Return all canonical necklaces for (n, u), sorted by descending min_rho."""
    seen: set = set()
    rows = []
    for seq in all_words_with_u(n, u):
        canonical = canonical_parity_vector(seq)
        if canonical in seen:
            continue
        seen.add(canonical)
        rep = extrema_report(canonical)
        rows.append({
            "canonical": rep.canonical,
            "min_rho": rep.min_rho_val,
            "max_rho": rep.max_rho_val,
            "rho_spread": rep.max_rho_val - rep.min_rho_val,
            "min_x": rep.min_x,
            "max_x": rep.max_x,
            "max_ones_run": rep.max_ones_run,
            "max_zeros_run": rep.max_zeros_run,
            "min_context": rep.min_context,
            "max_context": rep.max_context,
        })
    return pd.DataFrame(rows).sort_values(["min_rho", "rho_spread"], ascending=[False, True])


def small_case_catalogue(n_min: int = 3, n_max: int = 14) -> pd.DataFrame:
    """Compare the exhaustive winner with AB at the max positive one-count."""
    rows = []
    for n in range(n_min, n_max + 1):
        u = max_one_count_positive_denom(n)
        if u <= 0 or u > n or 2**n - 3**u <= 0:
            continue
        df = exhaustive_minimax(n, u)
        winner = df.iloc[0]
        try:
            ab = canonical_parity_vector(uniform_ab_parity_vector(n, u))
            ab_rep = extrema_report(ab)
            ab_min_rho = ab_rep.min_rho_val
            ab_is_winner = ab_rep.canonical == winner["canonical"]
            ab_word = ab_rep.canonical
        except ValueError:
            ab_min_rho = ab_word = None
            ab_is_winner = False
        rows.append({
            "n": n,
            "u": u,
            "D": 2**n - 3**u,
            "winner": winner["canonical"],
            "winner_min_rho": int(winner["min_rho"]),
            "winner_min_ctx": winner["min_context"],
            "winner_max_ctx": winner["max_context"],
            "ab_word": ab_word,
            "ab_min_rho": ab_min_rho,
            "ab_is_winner": ab_is_winner,
        })
    return pd.DataFrame(rows)


# ── Rho-to-x display tables ───────────────────────────────────────────────────


def rho_x_table(seq) -> pd.DataFrame:
    """Show rho_k and x_k side by side for every rotation of a parity word."""
    b = canonical_parity_vector(seq)
    D = cycle_denominator(b)
    rhos = rho_vector(b)
    xs = cycle_coordinate_vector(b)
    n = len(b)
    return pd.DataFrame({
        "k": list(range(n)),
        "rot_k": ["".join(str(b[(i + k) % n]) for i in range(n)) for k in range(n)],
        "rho_k": list(rhos),
        "x_k": [str(x) for x in xs],
        "x_float": [round(float(x), 4) for x in xs],
        "D_divides_rho": [r % D == 0 for r in rhos],
        "parity_ok": [
            int(xs[k]) % 2 == b[k] if xs[k].denominator == 1 else None
            for k in range(n)
        ],
    }).assign(D=D, n=n, u=one_count(b))


def x_summary_frame(examples: dict[str, tuple[int, ...]]) -> pd.DataFrame:
    """For each named word, show min_x, max_x, denominator, and integer coordinate count."""
    rows = []
    for label, seq in examples.items():
        b = canonical_parity_vector(seq)
        D = cycle_denominator(b)
        xs = cycle_coordinate_vector(b)
        rhos = rho_vector(b)
        denoms = [x.denominator for x in xs]
        integer_count = sum(1 for d in denoms if d == 1)
        rows.append({
            "label": label,
            "D": D,
            "min_rho": min(rhos),
            "min_x": str(min(xs)),
            "min_x_float": round(float(min(xs)), 4),
            "max_x": str(max(xs)),
            "max_x_float": round(float(max(xs)), 4),
            "distinct_denoms": sorted(set(denoms)),
            "integer_coords": integer_count,
            "any_integer": integer_count > 0,
        })
    return pd.DataFrame(rows)
