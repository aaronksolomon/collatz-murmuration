"""Sweep block length limits and summarize L1B HSE failure geometry."""
# ruff: noqa: C901, E402

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_high_suffix_escape import integer_shadow_values, parse_word, prefix_multipliers
from tools.probe_l1b_hse_block_certificates import _block_forcing, _find_partition


@dataclass(frozen=True)
class SweepRecord:
    """One row/length sweep summary."""

    length: int
    odd_steps: int
    block_limit: int
    records: int
    certified: int
    failures: int
    ridge_count_min: int
    ridge_count_max: int
    best_reach_q50: float
    best_reach_q90: float
    best_reach_max: int
    deficit_min: int
    deficit_q50: float
    deficit_q90: float
    deficit_max: int
    deficit_1_count: int
    terminal_absorber_found: int
    terminal_absorber_q50: float
    terminal_absorber_q90: float
    terminal_absorber_max: int
    whole_cycle_positive_q50: float
    whole_cycle_positive_max: int


@dataclass(frozen=True)
class FailureRecord:
    """One failure diagnostic row for optional detail CSV."""

    length: int
    odd_steps: int
    start: int
    block_limit: int
    ridge_count: int
    best_reach: int
    best_deficit: int
    best_cut_ridge: int
    terminal_absorber_length: int
    whole_cycle_positive_cuts: int
    max_psi_scaled_n: float
    word: str


def _fmt(value: float | int | None) -> str:
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    if not isfinite(value):
        return "-"
    if abs(value) >= 100:
        return f"{value:.2f}"
    if abs(value) >= 10:
        return f"{value:.3f}"
    return f"{value:.6f}"


def _quantile(values: list[float], fraction: float) -> float:
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return float("nan")
    return finite[round(fraction * (len(finite) - 1))]


def _ridge_phases(ab_word: tuple[int, ...], ab_heights: tuple[Fraction, ...]) -> tuple[int, ...]:
    local_max = {
        phase
        for phase in range(len(ab_word))
        if ab_heights[phase] >= ab_heights[(phase - 1) % len(ab_word)]
        and ab_heights[phase] >= ab_heights[(phase + 1) % len(ab_word)]
    }
    block_ends = {phase for phase, bit in enumerate(ab_word) if bit == 0 and ab_word[(phase - 1) % len(ab_word)] == 1}
    if local_max != block_ends:
        raise ValueError(f"AB ridge descriptions disagree: {sorted(local_max ^ block_ends)[:8]}")
    return tuple(sorted(local_max))


def _segment_word(word: tuple[int, ...], start: int, stop: int) -> tuple[int, ...]:
    length = len(word)
    distance = (stop - start) % length
    return tuple(word[(start + offset) % length] for offset in range(distance))


def _prefix(values: list[int]) -> list[int]:
    result = [0]
    for value in values:
        result.append(result[-1] + value)
    return result


def _state_from_row(
    row: dict[str, str],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[int, int, int, tuple[int, ...], tuple[int, ...], tuple[int, ...], tuple[int, ...], int, str] | None:
    word = parse_word(row["word"])
    n = int(row["length"])
    u = int(row["odd_steps"])
    cap_bits = int(row["cap_bits"])
    suffix_stop = n - deficit_cap
    if suffix_stop <= cap_bits:
        raise ValueError("suffix window is empty")

    profile = cyclic_cocycle_profile(word)
    ab_word = uniform_ab_parity_vector(n, u)
    ab_profile = cyclic_cocycle_profile(ab_word)
    d_big = profile.denominator
    if d_big != ab_profile.denominator:
        raise AssertionError("row denominator mismatch")
    ab_floor = ab_profile.floor_coordinate
    m_num = int(ab_floor * d_big)
    if profile.floor_coordinate < floor_gate * ab_floor:
        return None
    suffix_min_x = min(profile.fixed_points[index] for index in range(cap_bits, suffix_stop))
    if suffix_min_x <= upper_gate * ab_floor:
        return None

    start = int(row["start"])
    terminal = int(row["terminal"])
    endpoint_delta = terminal - start
    shadow = integer_shadow_values(start, word)
    multipliers = prefix_multipliers(word)
    alpha = Fraction(endpoint_delta, 1) / (1 - profile.linear_part) / ab_floor
    q_values = tuple(Fraction(value, 1) / ab_floor for value in shadow[:-1])
    z_values = tuple(q + c * alpha for q, c in zip(q_values, multipliers[:-1], strict=True))
    if z_values != tuple(value / ab_floor for value in profile.fixed_points):
        raise AssertionError("shadow chart does not reconstruct fixed points")

    ab_heights = tuple(value - ab_floor for value in ab_profile.fixed_points)
    ridges = _ridge_phases(ab_word, ab_heights)
    ab_nums = tuple(int(value * d_big) for value in ab_profile.fixed_points)
    word_nums = tuple(int(value * d_big) for value in profile.fixed_points)
    psi = tuple(20 * n * (ab_nums[phase] - word_nums[phase]) - (17 * n + 200) * m_num for phase in ridges)
    gaps: list[int] = []
    odds: list[int] = []
    for index, ridge in enumerate(ridges):
        next_ridge = ridges[(index + 1) % len(ridges)]
        segment = _segment_word(word, ridge, next_ridge)
        gaps.append(len(segment))
        odds.append(sum(segment))
    return n, u, start, psi, tuple(gaps), tuple(odds), ridges, m_num, row["word"]


def _whole_cycle_positive_cuts(psi: tuple[int, ...], gaps: tuple[int, ...], odds: tuple[int, ...]) -> int:
    size = len(psi)
    psi_ext = [psi[index % size] for index in range(2 * size + 1)]
    gap_prefix = _prefix([gaps[index % size] for index in range(2 * size)])
    odd_prefix = _prefix([odds[index % size] for index in range(2 * size)])
    return sum(1 for cut in range(size) if _block_forcing(psi_ext, gap_prefix, odd_prefix, cut, cut + size) >= 0)


def _reach_and_terminal_absorber(
    psi: tuple[int, ...],
    gaps: tuple[int, ...],
    odds: tuple[int, ...],
    ridges: tuple[int, ...],
    *,
    limit: int,
) -> tuple[int, int, int, int]:
    size = len(psi)
    psi_ext = [psi[index % size] for index in range(2 * size + 1)]
    gap_prefix = _prefix([gaps[index % size] for index in range(2 * size)])
    odd_prefix = _prefix([odds[index % size] for index in range(2 * size)])
    best_reach = -1
    best_deficit = size
    best_cut_ridge = -1
    best_absorber = 0
    for cut in range(size):
        end = cut + size
        reachable = [False] * (size + 1)
        reachable[0] = True
        for pos in range(cut, end):
            if not reachable[pos - cut]:
                continue
            for nxt in range(pos + 1, min(end, pos + limit) + 1):
                if _block_forcing(psi_ext, gap_prefix, odd_prefix, pos, nxt) >= 0:
                    reachable[nxt - cut] = True
        max_reach = max(index for index, value in enumerate(reachable) if value)
        absorber = 0
        for pos in range(end - 1, cut - 1, -1):
            if not reachable[pos - cut]:
                continue
            length = end - pos
            if length <= limit:
                continue
            if _block_forcing(psi_ext, gap_prefix, odd_prefix, pos, end) >= 0:
                absorber = length
                break
        candidate = (max_reach, -absorber if absorber else -(size + 1))
        current = (best_reach, -best_absorber if best_absorber else -(size + 1))
        if candidate > current:
            best_reach = max_reach
            best_deficit = size - max_reach
            best_cut_ridge = ridges[cut]
            best_absorber = absorber
    return best_reach, best_deficit, best_cut_ridge, best_absorber


def run_sweep(
    paths: tuple[Path, ...],
    *,
    limits: tuple[int, ...],
    detail_limits: frozenset[int],
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[tuple[SweepRecord, ...], tuple[FailureRecord, ...]]:
    states = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                state = _state_from_row(row, deficit_cap=deficit_cap, floor_gate=floor_gate, upper_gate=upper_gate)
                if state is not None:
                    states.append(state)

    failures: list[FailureRecord] = []
    summaries: list[SweepRecord] = []
    for limit in limits:
        grouped: dict[tuple[int, int], list[FailureRecord | None]] = defaultdict(list)
        certified_counts: Counter[tuple[int, int]] = Counter()
        total_counts: Counter[tuple[int, int]] = Counter()
        ridge_counts: dict[tuple[int, int], list[int]] = defaultdict(list)
        for n, u, start, psi, gaps, odds, ridges, m_num, word_text in states:
            key = (n, u)
            total_counts[key] += 1
            ridge_counts[key].append(len(psi))
            if _find_partition(psi, gaps, odds, max_block_length=limit) is not None:
                certified_counts[key] += 1
                grouped[key].append(None)
                continue
            if limit not in detail_limits:
                grouped[key].append(None)
                continue
            reach, deficit, cut_ridge, absorber = _reach_and_terminal_absorber(
                psi,
                gaps,
                odds,
                ridges,
                limit=limit,
            )
            record = FailureRecord(
                length=n,
                odd_steps=u,
                start=start,
                block_limit=limit,
                ridge_count=len(psi),
                best_reach=reach,
                best_deficit=deficit,
                best_cut_ridge=cut_ridge,
                terminal_absorber_length=absorber,
                whole_cycle_positive_cuts=_whole_cycle_positive_cuts(psi, gaps, odds),
                max_psi_scaled_n=float(Fraction(max(psi), 20 * m_num)),
                word=word_text,
            )
            failures.append(record)
            grouped[key].append(record)

        for key in sorted(total_counts):
            row_failures = [item for item in grouped[key] if item is not None]
            reaches = [float(item.best_reach) for item in row_failures]
            deficits = [float(item.best_deficit) for item in row_failures]
            absorbers = [float(item.terminal_absorber_length) for item in row_failures if item.terminal_absorber_length]
            whole_cuts = [float(item.whole_cycle_positive_cuts) for item in row_failures]
            failure_count = total_counts[key] - certified_counts[key]
            summaries.append(
                SweepRecord(
                    length=key[0],
                    odd_steps=key[1],
                    block_limit=limit,
                    records=total_counts[key],
                    certified=certified_counts[key],
                    failures=failure_count,
                    ridge_count_min=min(ridge_counts[key]),
                    ridge_count_max=max(ridge_counts[key]),
                    best_reach_q50=_quantile(reaches, 0.5),
                    best_reach_q90=_quantile(reaches, 0.9),
                    best_reach_max=int(max(reaches)) if reaches else 0,
                    deficit_min=int(min(deficits)) if deficits else 0,
                    deficit_q50=_quantile(deficits, 0.5),
                    deficit_q90=_quantile(deficits, 0.9),
                    deficit_max=int(max(deficits)) if deficits else 0,
                    deficit_1_count=sum(1 for item in row_failures if item.best_deficit == 1),
                    terminal_absorber_found=len(absorbers),
                    terminal_absorber_q50=_quantile(absorbers, 0.5),
                    terminal_absorber_q90=_quantile(absorbers, 0.9),
                    terminal_absorber_max=int(max(absorbers)) if absorbers else 0,
                    whole_cycle_positive_q50=_quantile(whole_cuts, 0.5),
                    whole_cycle_positive_max=int(max(whole_cuts)) if whole_cuts else 0,
                )
            )
    return tuple(summaries), tuple(failures)


def _write_csv(path: Path, records: tuple[object, ...], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow([getattr(record, field) for field in fields])


def print_summary(records: tuple[SweepRecord, ...]) -> None:
    print("# L1B HSE Block Length Sweep")
    print()
    print("| L | row | records | certified | failures | deficit=1 | deficit q50/q90/max | absorber q50/q90/max |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|")
    for record in records:
        print(
            f"| {record.block_limit} | ({record.length},{record.odd_steps}) | "
            f"{record.records} | {record.certified} | {record.failures} | {record.deficit_1_count} | "
            f"{_fmt(record.deficit_q50)}/{_fmt(record.deficit_q90)}/{_fmt(record.deficit_max)} | "
            f"{_fmt(record.terminal_absorber_q50)}/{_fmt(record.terminal_absorber_q90)}/"
            f"{_fmt(record.terminal_absorber_max)} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="+")
    parser.add_argument("--limits", type=int, nargs="+", default=[8, 12, 16, 20, 24, 28, 32])
    parser.add_argument(
        "--detail-limits",
        type=int,
        nargs="*",
        default=[],
        help="Block limits for which to compute expensive reach/absorber diagnostics.",
    )
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=Fraction, default=Fraction(3, 20))
    parser.add_argument("--upper-gate", type=Fraction, default=Fraction(1, 4))
    parser.add_argument("--summary-csv", type=Path)
    parser.add_argument("--failure-csv", type=Path)
    args = parser.parse_args()
    summaries, failures = run_sweep(
        tuple(args.csv),
        limits=tuple(args.limits),
        detail_limits=frozenset(args.detail_limits),
        deficit_cap=args.deficit_cap,
        floor_gate=args.floor_gate,
        upper_gate=args.upper_gate,
    )
    print_summary(summaries)
    if args.summary_csv is not None:
        _write_csv(args.summary_csv, summaries, list(SweepRecord.__dataclass_fields__))
    if args.failure_csv is not None:
        _write_csv(args.failure_csv, failures, list(FailureRecord.__dataclass_fields__))


if __name__ == "__main__":
    main()
