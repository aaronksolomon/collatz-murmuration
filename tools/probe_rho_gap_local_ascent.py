"""Probe local ascent for rho gap-vector necklaces."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from collections import Counter
from itertools import combinations
from time import perf_counter

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()


GapVector = tuple[int, ...]


def rotations(gaps: GapVector) -> tuple[GapVector, ...]:
    """Return all cyclic rotations of a gap vector."""
    return tuple(gaps[index:] + gaps[:index] for index in range(len(gaps)))


def canonical(gaps: GapVector) -> GapVector:
    """Return the lexicographically least cyclic rotation."""
    return min(rotations(gaps))


def phi(gaps: GapVector) -> int:
    """Return the one-root rho value in zero-gap coordinates."""
    odd_steps = len(gaps)
    prefix_zeros = 0
    total = 3 ** (odd_steps - 1)
    for term_index in range(1, odd_steps):
        prefix_zeros += 1 + gaps[term_index - 1]
        total += 2**prefix_zeros * 3 ** (odd_steps - 1 - term_index)
    return total


def rho_values(gaps: GapVector) -> tuple[int, ...]:
    """Return one-root rho values for every gap rotation."""
    return tuple(phi(rotation) for rotation in rotations(gaps))


def min_rho(gaps: GapVector) -> int:
    """Return the cyclic one-root rho minimum."""
    return min(rho_values(gaps))


def is_balanced(gaps: GapVector) -> bool:
    """Return whether every equal-length cyclic interval has sums differing by at most one."""
    odd_steps = len(gaps)
    for length in range(1, odd_steps + 1):
        interval_sums = [
            sum(gaps[(start + offset) % odd_steps] for offset in range(length))
            for start in range(odd_steps)
        ]
        if max(interval_sums) - min(interval_sums) > 1:
            return False
    return True


def mechanical_gap(odd_steps: int, zero_steps: int) -> GapVector:
    """Return the lower mechanical / Christoffel zero-gap vector."""
    return tuple(
        ((index + 1) * zero_steps) // odd_steps - (index * zero_steps) // odd_steps
        for index in range(odd_steps)
    )


def floor_envelope(odd_steps: int, zero_steps: int) -> int:
    """Return the floor-envelope high endpoint for one `(u, z)` row."""
    return sum(
        2 ** (term_index + (term_index * zero_steps) // odd_steps)
        * 3 ** (odd_steps - 1 - term_index)
        for term_index in range(odd_steps)
    )


def gap_compositions(parts: int, total: int) -> tuple[GapVector, ...]:
    """Return all weak compositions of total into parts."""
    if parts <= 0:
        raise ValueError("parts must be positive")
    if total < 0:
        raise ValueError("total must be nonnegative")
    if parts == 1:
        return ((total,),)

    result: list[GapVector] = []
    for cuts in combinations(range(total + parts - 1), parts - 1):
        previous = -1
        gaps: list[int] = []
        for cut in (*cuts, total + parts - 1):
            gaps.append(cut - previous - 1)
            previous = cut
        result.append(tuple(gaps))
    return tuple(result)


def adjacent_transfers(gaps: GapVector) -> tuple[GapVector, ...]:
    """Return canonical gap vectors from all adjacent unit transfers in both directions."""
    odd_steps = len(gaps)
    outputs: set[GapVector] = set()
    for donor, value in enumerate(gaps):
        if value == 0:
            continue
        for direction in (-1, 1):
            receiver = (donor + direction) % odd_steps
            moved = list(gaps)
            moved[donor] -= 1
            moved[receiver] += 1
            outputs.add(canonical(tuple(moved)))
    return tuple(sorted(outputs))


def has_sorted_ascent(gaps: GapVector) -> bool:
    """Return whether some adjacent transfer lexicographically raises sorted rho values."""
    current = tuple(sorted(rho_values(gaps)))
    return any(
        tuple(sorted(rho_values(next_gaps))) > current
        for next_gaps in adjacent_transfers(gaps)
    )


def summarize_exact_row(odd_steps: int, zero_steps: int) -> None:
    """Print exact local-ascent diagnostics for one gap row."""
    start = perf_counter()
    seen: set[GapVector] = set()
    local_maxima: list[GapVector] = []
    nonbalanced_without_ascent: list[GapVector] = []
    nonbalanced_without_sorted_ascent: list[GapVector] = []
    max_value = -1
    max_necklaces: list[GapVector] = []
    counts: Counter[str] = Counter()

    for gaps in gap_compositions(odd_steps, zero_steps):
        gap_necklace = canonical(gaps)
        if gap_necklace in seen:
            continue
        seen.add(gap_necklace)
        value = min_rho(gap_necklace)
        balanced = is_balanced(gap_necklace)
        counts["balanced" if balanced else "nonbalanced"] += 1

        if value > max_value:
            max_value = value
            max_necklaces = [gap_necklace]
        elif value == max_value:
            max_necklaces.append(gap_necklace)

        transfer_values = [min_rho(next_gaps) for next_gaps in adjacent_transfers(gap_necklace)]
        if transfer_values and max(transfer_values) <= value:
            local_maxima.append(gap_necklace)

        if not balanced:
            if not any(next_value > value for next_value in transfer_values):
                nonbalanced_without_ascent.append(gap_necklace)
            if not has_sorted_ascent(gap_necklace):
                nonbalanced_without_sorted_ascent.append(gap_necklace)

    mechanical = canonical(mechanical_gap(odd_steps, zero_steps))
    envelope = floor_envelope(odd_steps, zero_steps)
    elapsed = perf_counter() - start

    print(f"row u={odd_steps} z={zero_steps} necklaces={len(seen)} elapsed={elapsed:.3f}s")
    print(f"  balanced={counts['balanced']} nonbalanced={counts['nonbalanced']}")
    print(
        f"  floor_envelope={envelope} "
        f"mechanical_min_rho={min_rho(mechanical)} max_min_rho={max_value}"
    )
    print(f"  mechanical={mechanical}")
    print(f"  global_maxima={len(max_necklaces)} {max_necklaces[:3]}")
    print(f"  local_maxima={len(local_maxima)} {local_maxima[:3]}")
    print(
        "  nonbalanced_without_ascent="
        f"{len(nonbalanced_without_ascent)} {nonbalanced_without_ascent[:3]}"
    )
    print(
        "  nonbalanced_without_sorted_ascent="
        f"{len(nonbalanced_without_sorted_ascent)} {nonbalanced_without_sorted_ascent[:3]}"
    )


def random_gap(parts: int, total: int, rng: random.Random) -> GapVector:
    """Return a uniformly sampled weak composition by random separators."""
    if parts == 1:
        return (total,)
    cuts = sorted(rng.sample(range(total + parts - 1), parts - 1))
    previous = -1
    gaps: list[int] = []
    for cut in [*cuts, total + parts - 1]:
        gaps.append(cut - previous - 1)
        previous = cut
    return tuple(gaps)


def summarize_random_row(odd_steps: int, zero_steps: int, *, samples: int, seed: int) -> None:
    """Print random local-ascent diagnostics for one gap row."""
    rng = random.Random(seed)
    failures: Counter[str] = Counter()
    checked = 0
    for _ in range(samples):
        gaps = canonical(random_gap(odd_steps, zero_steps, rng))
        if is_balanced(gaps):
            continue
        checked += 1
        value = min_rho(gaps)
        transfer_values = [min_rho(next_gaps) for next_gaps in adjacent_transfers(gaps)]
        if not any(next_value > value for next_value in transfer_values):
            failures["ascent"] += 1
            print(f"  ascent failure: {gaps}")
            break
        if not has_sorted_ascent(gaps):
            failures["sorted"] += 1
            print(f"  sorted-ascent failure: {gaps}")
            break

    print(
        f"random row u={odd_steps} z={zero_steps} samples={samples} "
        f"nonbalanced_checked={checked} failures={dict(failures)}"
    )


def parse_row(value: str) -> tuple[int, int]:
    """Parse a row as `u,z`."""
    try:
        odd_steps_text, zero_steps_text = value.split(",", maxsplit=1)
        odd_steps = int(odd_steps_text)
        zero_steps = int(zero_steps_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form u,z") from exc

    if odd_steps <= 0 or zero_steps < 0:
        raise argparse.ArgumentTypeError("rows require u > 0 and z >= 0")
    return odd_steps, zero_steps


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rows", nargs="+", type=parse_row, help="Rows as u,z gap counts")
    parser.add_argument("--random-samples", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260526)
    args = parser.parse_args()

    for odd_steps, zero_steps in args.rows:
        if args.random_samples:
            summarize_random_row(
                odd_steps,
                zero_steps,
                samples=args.random_samples,
                seed=args.seed,
            )
        else:
            summarize_exact_row(odd_steps, zero_steps)


if __name__ == "__main__":
    main()
