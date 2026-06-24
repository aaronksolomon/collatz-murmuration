"""Audit terminal shields against cap-contact Gamma/H_p data."""
# ruff: noqa: C901, E402

from __future__ import annotations

import argparse
import csv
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
from tools.probe_l5_adversarial_cap_residue import (
    active_cell_interval_for_root,
    affine_data,
    harmful_middle_audit,
    prefix_affine_data,
    transport_data_to_entrance_fast,
)


@dataclass(frozen=True)
class ShieldCapRecord:
    """One terminal-shield to cap-contact ledger row."""

    length: int
    odd_steps: int
    start: int
    block_limit: int
    ridge_count: int
    best_cut_ridge: int
    best_reach: int
    best_deficit: int
    terminal_absorber_length: int
    terminal_debt_scaled: float
    terminal_phase: int
    source_phase: int
    terminal_gamma_scaled_n: float
    source_gamma_scaled_n: float
    best_positive_phase: int
    best_positive_gamma_scaled_n: float
    hard_band_phase: int
    hard_band_gamma_scaled_n: float
    above_hard_band_phase: int
    above_hard_band_scaled_n: float
    above_hard_band_has_active_interval: int
    above_hard_band_q_in_h: int
    above_hard_band_h_count: int
    hard_band_has_active_interval: int
    hard_band_q_in_h: int
    hard_band_h_count: int
    terminal_has_active_interval: int
    terminal_q_in_h: int
    terminal_h_count: int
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


def _prefix_base_q(word: tuple[int, ...], cap_bits: int) -> int:
    prefix = word[:cap_bits]
    prefix_modulus = 1 << cap_bits
    prefix_odd_steps, prefix_offset = prefix_affine_data(prefix)
    return (
        pow(3, prefix_odd_steps)
        * ((-pow(pow(3, prefix_odd_steps, prefix_modulus), -1, prefix_modulus) * prefix_offset) % prefix_modulus)
        + prefix_offset
    ) // prefix_modulus


def _best_reach_state(
    psi: tuple[int, ...],
    gaps: tuple[int, ...],
    odds: tuple[int, ...],
    ridges: tuple[int, ...],
    *,
    limit: int,
) -> tuple[int, int, int, int, int, int]:
    size = len(psi)
    psi_ext = [psi[index % size] for index in range(2 * size + 1)]
    gap_prefix = _prefix([gaps[index % size] for index in range(2 * size)])
    odd_prefix = _prefix([odds[index % size] for index in range(2 * size)])
    best: tuple[int, int, int, int, int, int] | None = None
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
        h = end - 1
        source = cut + max_reach
        terminal_debt = _block_forcing(psi_ext, gap_prefix, odd_prefix, h, end)
        absorber = 0
        for pos in range(h, cut - 1, -1):
            if not reachable[pos - cut]:
                continue
            length = end - pos
            if length <= limit:
                continue
            if _block_forcing(psi_ext, gap_prefix, odd_prefix, pos, end) >= 0:
                absorber = length
                break
        candidate = (max_reach, absorber, cut, source, h, terminal_debt)
        if best is None or (candidate[0], candidate[1]) > (best[0], best[1]):
            best = candidate
    if best is None:
        raise AssertionError("no best reach state")
    return best


def _gamma_scaled_n(
    *,
    phase: int,
    q_value: int,
    transports,
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    n: int,
) -> Fraction:
    transport = transports[phase]
    q_p = Fraction((1 << transport.ell) * q_value - transport.offset, 3**transport.odd)
    return n * (ab_values[phase] - q_p) / ab_floor


def _active_h_status(
    *,
    phase: int,
    q_value: int,
    affine,
    transports,
    ab_values: tuple[Fraction, ...],
    ab_floor: Fraction,
    floor_gate: Fraction,
    epsilon: Fraction,
) -> tuple[int, int, int]:
    interval = active_cell_interval_for_root(
        minimizer=phase,
        affine=affine,
        ab_values=ab_values,
        ab_floor=ab_floor,
        floor_gate=floor_gate,
        epsilon=epsilon,
    )
    if interval is None:
        return 0, 0, 0
    h_audit = harmful_middle_audit(interval=interval, q_value=q_value, transport=transports[phase])
    return 1, int(h_audit.prefix_in_harmful_middle), h_audit.q_count


def _score_row(
    row: dict[str, str],
    *,
    block_limit: int,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
    centered_scaled_gate: Fraction,
) -> ShieldCapRecord | None:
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

    ab_values = tuple(ab_profile.fixed_points)
    ab_heights = tuple(value - ab_floor for value in ab_values)
    ridges = _ridge_phases(ab_word, ab_heights)
    ab_nums = tuple(int(value * d_big) for value in ab_values)
    word_nums = tuple(int(value * d_big) for value in profile.fixed_points)
    psi = tuple(20 * n * (ab_nums[phase] - word_nums[phase]) - (17 * n + 200) * m_num for phase in ridges)
    gaps: list[int] = []
    odds: list[int] = []
    for index, ridge in enumerate(ridges):
        next_ridge = ridges[(index + 1) % len(ridges)]
        segment = _segment_word(word, ridge, next_ridge)
        gaps.append(len(segment))
        odds.append(sum(segment))
    if _find_partition(psi, tuple(gaps), tuple(odds), max_block_length=block_limit) is not None:
        return None

    best_reach, absorber, cut, source, h, terminal_debt = _best_reach_state(
        psi,
        tuple(gaps),
        tuple(odds),
        ridges,
        limit=block_limit,
    )
    q_value = _prefix_base_q(word, cap_bits)
    transports = transport_data_to_entrance_fast(word, entrance=cap_bits)
    affine = affine_data(transports)
    epsilon = centered_scaled_gate / n
    terminal_phase = ridges[h % len(ridges)]
    source_phase = ridges[source % len(ridges)]
    gamma_values = [
        (
            phase,
            _gamma_scaled_n(
                phase=phase, q_value=q_value, transports=transports, ab_values=ab_values, ab_floor=ab_floor, n=n
            ),
        )
        for phase in range(n)
    ]
    positive = [(phase, value) for phase, value in gamma_values if value > 0]
    best_positive_phase, best_positive_gamma = (
        min(positive, key=lambda item: item[1]) if positive else (-1, Fraction(0))
    )
    hard_band = [(phase, value) for phase, value in positive if value <= centered_scaled_gate]
    hard_band_phase, hard_band_gamma = min(hard_band, key=lambda item: item[1]) if hard_band else (-1, Fraction(0))
    above_values = [(phase, -value) for phase, value in gamma_values if value < 0]
    above_hard_band = [(phase, value) for phase, value in above_values if value <= centered_scaled_gate]
    above_hard_band_phase, above_hard_band_gamma = (
        min(above_hard_band, key=lambda item: item[1]) if above_hard_band else (-1, Fraction(0))
    )
    if hard_band_phase >= 0:
        hard_active, hard_q_in_h, hard_h_count = _active_h_status(
            phase=hard_band_phase,
            q_value=q_value,
            affine=affine,
            transports=transports,
            ab_values=ab_values,
            ab_floor=ab_floor,
            floor_gate=floor_gate,
            epsilon=epsilon,
        )
    else:
        hard_active, hard_q_in_h, hard_h_count = 0, 0, 0
    if above_hard_band_phase >= 0:
        above_active, above_q_in_h, above_h_count = _active_h_status(
            phase=above_hard_band_phase,
            q_value=q_value,
            affine=affine,
            transports=transports,
            ab_values=ab_values,
            ab_floor=ab_floor,
            floor_gate=floor_gate,
            epsilon=epsilon,
        )
    else:
        above_active, above_q_in_h, above_h_count = 0, 0, 0
    terminal_active, terminal_q_in_h, terminal_h_count = _active_h_status(
        phase=terminal_phase,
        q_value=q_value,
        affine=affine,
        transports=transports,
        ab_values=ab_values,
        ab_floor=ab_floor,
        floor_gate=floor_gate,
        epsilon=epsilon,
    )
    return ShieldCapRecord(
        length=n,
        odd_steps=u,
        start=start,
        block_limit=block_limit,
        ridge_count=len(ridges),
        best_cut_ridge=ridges[cut],
        best_reach=best_reach,
        best_deficit=len(ridges) - best_reach,
        terminal_absorber_length=absorber,
        terminal_debt_scaled=float(Fraction(terminal_debt, 20 * m_num)),
        terminal_phase=terminal_phase,
        source_phase=source_phase,
        terminal_gamma_scaled_n=float(
            _gamma_scaled_n(
                phase=terminal_phase,
                q_value=q_value,
                transports=transports,
                ab_values=ab_values,
                ab_floor=ab_floor,
                n=n,
            )
        ),
        source_gamma_scaled_n=float(
            _gamma_scaled_n(
                phase=source_phase,
                q_value=q_value,
                transports=transports,
                ab_values=ab_values,
                ab_floor=ab_floor,
                n=n,
            )
        ),
        best_positive_phase=best_positive_phase,
        best_positive_gamma_scaled_n=float(best_positive_gamma),
        hard_band_phase=hard_band_phase,
        hard_band_gamma_scaled_n=float(hard_band_gamma),
        above_hard_band_phase=above_hard_band_phase,
        above_hard_band_scaled_n=float(above_hard_band_gamma),
        above_hard_band_has_active_interval=above_active,
        above_hard_band_q_in_h=above_q_in_h,
        above_hard_band_h_count=above_h_count,
        hard_band_has_active_interval=hard_active,
        hard_band_q_in_h=hard_q_in_h,
        hard_band_h_count=hard_h_count,
        terminal_has_active_interval=terminal_active,
        terminal_q_in_h=terminal_q_in_h,
        terminal_h_count=terminal_h_count,
        max_psi_scaled_n=float(Fraction(max(psi), 20 * m_num)),
        word=row["word"],
    )


def read_records(
    paths: tuple[Path, ...],
    *,
    block_limit: int,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
    centered_scaled_gate: Fraction,
) -> tuple[ShieldCapRecord, ...]:
    records: list[ShieldCapRecord] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                record = _score_row(
                    row,
                    block_limit=block_limit,
                    deficit_cap=deficit_cap,
                    floor_gate=floor_gate,
                    upper_gate=upper_gate,
                    centered_scaled_gate=centered_scaled_gate,
                )
                if record is not None:
                    records.append(record)
    return tuple(records)


def _write_csv(path: Path, records: tuple[ShieldCapRecord, ...]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(list(ShieldCapRecord.__dataclass_fields__))
        for record in records:
            writer.writerow([getattr(record, field) for field in ShieldCapRecord.__dataclass_fields__])


def print_summary(records: tuple[ShieldCapRecord, ...]) -> None:
    print("# L1B HSE Shield-To-Cap Ledger")
    print()
    print(f"Records: `{len(records)}`")
    print()
    if not records:
        return
    print("## Global Checks")
    print()
    print(f"deficit-1 records: `{sum(1 for record in records if record.best_deficit == 1)}`")
    print(f"records with terminal absorber: `{sum(1 for record in records if record.terminal_absorber_length)}`")
    print(f"records with some hard-band Gamma phase: `{sum(1 for record in records if record.hard_band_phase >= 0)}`")
    print(
        "records with some opposite-sign hard-band phase: "
        f"`{sum(1 for record in records if record.above_hard_band_phase >= 0)}`"
    )
    print(
        "records with hard-band Gamma phase and active interval: "
        f"`{sum(1 for record in records if record.hard_band_has_active_interval)}`"
    )
    print(f"records with hard-band Q_b in H_p: `{sum(1 for record in records if record.hard_band_q_in_h)}`")
    print(
        "records with opposite-sign hard-band Q_b in H_p: "
        f"`{sum(1 for record in records if record.above_hard_band_q_in_h)}`"
    )
    print(f"records with terminal phase Q_b in H_p: `{sum(1 for record in records if record.terminal_q_in_h)}`")
    print()
    print("## By Row")
    print()
    print(
        "| row | records | deficit=1 | terminal absorber | hard-band phase | "
        "opposite hard | hard active | hard Qb in H | opposite H | terminal Qb in H | best gamma*n q50/q90/max |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row_key in sorted({(record.length, record.odd_steps) for record in records}):
        selected = [record for record in records if (record.length, record.odd_steps) == row_key]
        best_gamma = [record.best_positive_gamma_scaled_n for record in selected if record.best_positive_phase >= 0]
        print(
            f"| {row_key} | {len(selected)} | "
            f"{sum(1 for record in selected if record.best_deficit == 1)} | "
            f"{sum(1 for record in selected if record.terminal_absorber_length)} | "
            f"{sum(1 for record in selected if record.hard_band_phase >= 0)} | "
            f"{sum(1 for record in selected if record.above_hard_band_phase >= 0)} | "
            f"{sum(1 for record in selected if record.hard_band_has_active_interval)} | "
            f"{sum(1 for record in selected if record.hard_band_q_in_h)} | "
            f"{sum(1 for record in selected if record.above_hard_band_q_in_h)} | "
            f"{sum(1 for record in selected if record.terminal_q_in_h)} | "
            f"{_fmt(_quantile(best_gamma, 0.5))}/{_fmt(_quantile(best_gamma, 0.9))}/"
            f"{_fmt(max(best_gamma) if best_gamma else 0)} |"
        )
    print()
    print("## First Rows")
    print()
    print(
        "| row | start | L | deficit | absorber | terminal phase/gamma*n | "
        "best phase/gamma*n | hard phase/gamma*n | opposite hard phase/gap*n | hard active/H |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for record in records[:20]:
        print(
            f"| ({record.length},{record.odd_steps}) | {record.start} | {record.block_limit} | "
            f"{record.best_deficit} | {record.terminal_absorber_length} | "
            f"{record.terminal_phase}/{_fmt(record.terminal_gamma_scaled_n)} | "
            f"{record.best_positive_phase}/{_fmt(record.best_positive_gamma_scaled_n)} | "
            f"{record.hard_band_phase}/{_fmt(record.hard_band_gamma_scaled_n)} | "
            f"{record.above_hard_band_phase}/{_fmt(record.above_hard_band_scaled_n)} | "
            f"{record.hard_band_has_active_interval}/{record.hard_band_q_in_h} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="+")
    parser.add_argument("--block-limit", type=int, default=32)
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=Fraction, default=Fraction(3, 20))
    parser.add_argument("--upper-gate", type=Fraction, default=Fraction(1, 4))
    parser.add_argument("--centered-scaled-gate", type=Fraction, default=Fraction(10, 1))
    parser.add_argument("--record-csv", type=Path)
    args = parser.parse_args()
    records = read_records(
        tuple(args.csv),
        block_limit=args.block_limit,
        deficit_cap=args.deficit_cap,
        floor_gate=args.floor_gate,
        upper_gate=args.upper_gate,
        centered_scaled_gate=args.centered_scaled_gate,
    )
    print_summary(records)
    if args.record_csv is not None:
        _write_csv(args.record_csv, records)


if __name__ == "__main__":
    main()
