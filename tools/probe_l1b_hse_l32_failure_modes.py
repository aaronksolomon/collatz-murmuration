"""Explain why L32 block certificates fail for L1B HSE records."""
# ruff: noqa: C901, E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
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
class FailureModeRecord:
    """One L32 failure explanation."""

    length: int
    odd_steps: int
    start: int
    ridge_count: int
    minimal_block_length: int
    minimal_blocks: int
    minimal_max_block_length: int
    whole_cycle_positive_cuts: int
    best_l32_reach: int
    best_l32_deficit: int
    best_l32_cut_ridge: int
    best_l32_boundary_edges: int
    best_l32_boundary_max_scaled: float
    best_l32_boundary_min_scaled: float
    max_psi_scaled_n: float
    bad_motif_count: int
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
) -> tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...], tuple[int, ...], int, int, str] | None:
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
    segments: list[str] = []
    for index, ridge in enumerate(ridges):
        next_ridge = ridges[(index + 1) % len(ridges)]
        segment = _segment_word(word, ridge, next_ridge)
        gaps.append(len(segment))
        odds.append(sum(segment))
        segments.append("".join(str(bit) for bit in segment))
    return psi, tuple(gaps), tuple(odds), ridges, m_num, d_big, ",".join(segments)


def _minimal_partition_length(
    psi: tuple[int, ...], gaps: tuple[int, ...], odds: tuple[int, ...]
) -> tuple[int, int, int]:
    for limit in range(1, len(psi) + 1):
        partition = _find_partition(psi, gaps, odds, max_block_length=limit)
        if partition is not None:
            _cut, blocks, max_block, _min_block, _strict = partition
            return limit, blocks, max_block
    raise AssertionError("full-cycle block did not certify")


def _reach_diagnostics(
    psi: tuple[int, ...],
    gaps: tuple[int, ...],
    odds: tuple[int, ...],
    ridges: tuple[int, ...],
    *,
    limit: int,
    scale: int,
) -> tuple[int, int, int, int, float, float]:
    size = len(psi)
    psi_ext = [psi[index % size] for index in range(2 * size + 1)]
    gap_prefix = _prefix([gaps[index % size] for index in range(2 * size)])
    odd_prefix = _prefix([odds[index % size] for index in range(2 * size)])
    best: tuple[int, int, int, int, float, float] | None = None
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
        boundary_values: list[int] = []
        reachable_positions = [cut + index for index, value in enumerate(reachable) if value]
        for pos in reachable_positions:
            for nxt in range(pos + 1, min(end, pos + limit) + 1):
                if reachable[nxt - cut]:
                    continue
                boundary_values.append(_block_forcing(psi_ext, gap_prefix, odd_prefix, pos, nxt))
        if boundary_values:
            max_boundary = max(boundary_values)
            min_boundary = min(boundary_values)
        else:
            max_boundary = 0
            min_boundary = 0
        candidate = (
            max_reach,
            size - max_reach,
            ridges[cut],
            len(boundary_values),
            float(Fraction(max_boundary, scale)),
            float(Fraction(min_boundary, scale)),
        )
        if best is None or (candidate[0], candidate[4]) > (best[0], best[4]):
            best = candidate
    if best is None:
        raise AssertionError("no reach diagnostic")
    return best


def _whole_cycle_positive_cuts(psi: tuple[int, ...], gaps: tuple[int, ...], odds: tuple[int, ...]) -> int:
    size = len(psi)
    psi_ext = [psi[index % size] for index in range(2 * size + 1)]
    gap_prefix = _prefix([gaps[index % size] for index in range(2 * size)])
    odd_prefix = _prefix([odds[index % size] for index in range(2 * size)])
    return sum(1 for cut in range(size) if _block_forcing(psi_ext, gap_prefix, odd_prefix, cut, cut + size) >= 0)


def read_failures(
    paths: tuple[Path, ...],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
    failed_limit: int,
) -> tuple[FailureModeRecord, ...]:
    records: list[FailureModeRecord] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                state = _state_from_row(
                    row,
                    deficit_cap=deficit_cap,
                    floor_gate=floor_gate,
                    upper_gate=upper_gate,
                )
                if state is None:
                    continue
                psi, gaps, odds, ridges, m_num, _d_big, segments_text = state
                if _find_partition(psi, gaps, odds, max_block_length=failed_limit) is not None:
                    continue
                minimal_limit, minimal_blocks, minimal_max_block = _minimal_partition_length(psi, gaps, odds)
                scale = 20 * m_num
                reach, deficit, cut_ridge, boundary_count, boundary_max, boundary_min = _reach_diagnostics(
                    psi,
                    gaps,
                    odds,
                    ridges,
                    limit=failed_limit,
                    scale=scale,
                )
                bad_motifs = 0
                segments = segments_text.split(",")
                for index in range(len(segments)):
                    if (segments[index], segments[(index + 1) % len(segments)]) in {
                        ("00", "11"),
                        ("00", "111"),
                        ("001", "11"),
                        ("010", "11"),
                        ("100", "11"),
                    }:
                        bad_motifs += 1
                records.append(
                    FailureModeRecord(
                        length=int(row["length"]),
                        odd_steps=int(row["odd_steps"]),
                        start=int(row["start"]),
                        ridge_count=len(psi),
                        minimal_block_length=minimal_limit,
                        minimal_blocks=minimal_blocks,
                        minimal_max_block_length=minimal_max_block,
                        whole_cycle_positive_cuts=_whole_cycle_positive_cuts(psi, gaps, odds),
                        best_l32_reach=reach,
                        best_l32_deficit=deficit,
                        best_l32_cut_ridge=cut_ridge,
                        best_l32_boundary_edges=boundary_count,
                        best_l32_boundary_max_scaled=boundary_max,
                        best_l32_boundary_min_scaled=boundary_min,
                        max_psi_scaled_n=float(Fraction(max(psi), scale)),
                        bad_motif_count=bad_motifs,
                        word=row["word"],
                    )
                )
    return tuple(records)


def _write_csv(path: Path, records: tuple[FailureModeRecord, ...]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(list(FailureModeRecord.__dataclass_fields__))
        for record in records:
            writer.writerow([getattr(record, field) for field in FailureModeRecord.__dataclass_fields__])


def print_summary(records: tuple[FailureModeRecord, ...], *, failed_limit: int) -> None:
    print("# L1B HSE L32 Failure Mode Audit")
    print()
    print(f"Failed limit: `{failed_limit}`")
    print(f"Records: `{len(records)}`")
    print()
    if not records:
        return
    print("## Global Counts")
    print()
    print(f"minimal block lengths: `{Counter(record.minimal_block_length for record in records).most_common()}`")
    print(f"minimal block counts: `{Counter(record.minimal_blocks for record in records).most_common()}`")
    print(f"ridge counts: `{Counter(record.ridge_count for record in records).most_common()}`")
    print()
    print("## By Row")
    print()
    print(
        "| row | failures | ridge count | min L q50/q90/max | min blocks | "
        "best reach q50/max | reach deficit q50/min | whole-cycle cuts q50/max | bad motifs q50/q90 |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row_key in sorted({(record.length, record.odd_steps) for record in records}):
        selected = [record for record in records if (record.length, record.odd_steps) == row_key]
        min_l = [float(record.minimal_block_length) for record in selected]
        blocks = Counter(record.minimal_blocks for record in selected).most_common()
        reaches = [float(record.best_l32_reach) for record in selected]
        deficits = [float(record.best_l32_deficit) for record in selected]
        whole_cuts = [float(record.whole_cycle_positive_cuts) for record in selected]
        motifs = [float(record.bad_motif_count) for record in selected]
        print(
            f"| {row_key} | {len(selected)} | {selected[0].ridge_count} | "
            f"{_fmt(_quantile(min_l, 0.5))}/{_fmt(_quantile(min_l, 0.9))}/{_fmt(max(min_l))} | "
            f"{blocks[:4]} | "
            f"{_fmt(_quantile(reaches, 0.5))}/{_fmt(max(reaches))} | "
            f"{_fmt(_quantile(deficits, 0.5))}/{_fmt(min(deficits))} | "
            f"{_fmt(_quantile(whole_cuts, 0.5))}/{_fmt(max(whole_cuts))} | "
            f"{_fmt(_quantile(motifs, 0.5))}/{_fmt(_quantile(motifs, 0.9))} |"
        )
    print()
    print("## First Failure Examples")
    print()
    print("| row | start | ridges | min L | blocks | reach/deficit | boundary max/min | whole cuts | bad motifs |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for record in records[:20]:
        print(
            f"| ({record.length},{record.odd_steps}) | {record.start} | {record.ridge_count} | "
            f"{record.minimal_block_length} | {record.minimal_blocks} | "
            f"{record.best_l32_reach}/{record.best_l32_deficit} | "
            f"{_fmt(record.best_l32_boundary_max_scaled)}/{_fmt(record.best_l32_boundary_min_scaled)} | "
            f"{record.whole_cycle_positive_cuts} | {record.bad_motif_count} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="+")
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=Fraction, default=Fraction(3, 20))
    parser.add_argument("--upper-gate", type=Fraction, default=Fraction(1, 4))
    parser.add_argument("--failed-limit", type=int, default=32)
    parser.add_argument("--record-csv", type=Path)
    args = parser.parse_args()
    records = read_failures(
        tuple(args.csv),
        deficit_cap=args.deficit_cap,
        floor_gate=args.floor_gate,
        upper_gate=args.upper_gate,
        failed_limit=args.failed_limit,
    )
    print_summary(records, failed_limit=args.failed_limit)
    if args.record_csv is not None:
        _write_csv(args.record_csv, records)


if __name__ == "__main__":
    main()
