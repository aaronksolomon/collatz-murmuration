"""Audit cleared ridge-gap components for L1B HSE records."""
# ruff: noqa: C901, E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite, log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import affine_for_parity_vector, uniform_ab_parity_vector
from tools.probe_high_suffix_escape import (
    integer_shadow_values,
    parse_word,
    prefix_multipliers,
)


@dataclass(frozen=True)
class OmegaComponentRecord:
    """One active-ridge cleared-gap component audit row."""

    length: int
    odd_steps: int
    start: int
    contact_phase: int
    active_ridge: int
    active_ridge_height_rank: int
    segment_length: int
    segment_odd_count: int
    segment_offset_bits: float
    transport_log2: float
    omega_scaled_n: float
    omega_sharp_sign: int
    ab_numerator_over_m: float
    cap_over_m: float
    transported_contact_over_m: float
    segment_offset_over_m: float
    transported_total_over_m: float
    ab_minus_cap_over_m: float
    contact_z_over_m: float
    contact_slack_over_m: float
    ridge_family_count: int
    positive_ridge_count: int
    word: str


@dataclass(frozen=True)
class OmegaRidgeComponentRecord:
    """One positive-ridge component row."""

    length: int
    odd_steps: int
    start: int
    contact_phase: int
    ridge: int
    ridge_height_rank: int
    is_max_ridge: int
    segment_length: int
    segment_odd_count: int
    transport_log2: float
    omega_scaled_n: float
    ab_numerator_over_m: float
    cap_over_m: float
    transported_contact_over_m: float
    segment_offset_over_m: float
    transported_total_over_m: float
    ab_minus_cap_over_m: float
    contact_z_over_m: float
    contact_slack_over_m: float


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


def _int_log2(value: int) -> float:
    if value == 0:
        return float("-inf")
    value = abs(value)
    shift = max(0, value.bit_length() - 53)
    return shift + log2(value >> shift)


def _ridge_phases(ab_word: tuple[int, ...], ab_heights: tuple[Fraction, ...]) -> set[int]:
    local_max = {
        phase
        for phase in range(len(ab_word))
        if ab_heights[phase] >= ab_heights[(phase - 1) % len(ab_word)]
        and ab_heights[phase] >= ab_heights[(phase + 1) % len(ab_word)]
    }
    block_ends = {phase for phase, bit in enumerate(ab_word) if bit == 0 and ab_word[(phase - 1) % len(ab_word)] == 1}
    if local_max != block_ends:
        raise ValueError(f"AB ridge descriptions disagree: {sorted(local_max ^ block_ends)[:8]}")
    return local_max


def _segment_word(word: tuple[int, ...], start: int, stop: int) -> tuple[int, ...]:
    length = len(word)
    distance = (stop - start) % length
    return tuple(word[(start + offset) % length] for offset in range(distance))


def _segment_affine(word: tuple[int, ...], start: int, stop: int) -> tuple[int, int, int, int]:
    segment = _segment_word(word, start, stop)
    if not segment:
        return 0, 0, 1, 0
    affine = affine_for_parity_vector(segment)
    if affine.denominator != 2 ** len(segment):
        raise AssertionError("unexpected segment denominator")
    return len(segment), sum(segment), affine.coefficient, affine.offset


def _argmax(values: tuple[Fraction, ...], phases: set[int] | None = None) -> tuple[int, Fraction]:
    if phases is None:
        iterable = enumerate(values)
    else:
        iterable = ((phase, values[phase]) for phase in sorted(phases))
    return max(iterable, key=lambda item: item[1])


def _score_row(
    row: dict[str, str],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
) -> OmegaComponentRecord | None:
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    cap_bits = int(row["cap_bits"])
    suffix_stop = length - deficit_cap
    if suffix_stop <= cap_bits:
        raise ValueError("suffix window is empty")

    profile = cyclic_cocycle_profile(word)
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_profile = cyclic_cocycle_profile(ab_word)
    denominator = profile.denominator
    if denominator != ab_profile.denominator:
        raise AssertionError("row denominator mismatch")

    ab_floor = ab_profile.floor_coordinate
    m_numerator = int(ab_floor * denominator)
    if Fraction(m_numerator, denominator) != ab_floor:
        raise AssertionError("AB floor numerator is not integral")

    if profile.floor_coordinate < floor_gate * ab_floor:
        return None

    suffix_indices = range(cap_bits, suffix_stop)
    suffix_min_x = min(profile.fixed_points[index] for index in suffix_indices)
    if suffix_min_x <= upper_gate * ab_floor:
        return None

    start = int(row["start"])
    terminal = int(row["terminal"])
    endpoint_delta = terminal - start
    shadow = integer_shadow_values(start, word)
    multipliers = prefix_multipliers(word)
    alpha = Fraction(endpoint_delta, 1) / (1 - profile.linear_part) / ab_floor
    q_values = tuple(Fraction(value, 1) / ab_floor for value in shadow[:-1])
    c_values = multipliers[:-1]
    z_values = tuple(q + c * alpha for q, c in zip(q_values, c_values, strict=True))
    if z_values != tuple(value / ab_floor for value in profile.fixed_points):
        raise AssertionError("shadow chart does not reconstruct fixed points")

    ab_heights = tuple(value - ab_floor for value in ab_profile.fixed_points)
    h_values = tuple(value / ab_floor for value in ab_heights)
    ridge_phases = _ridge_phases(ab_word, ab_heights)
    height_ranks = {
        phase: rank
        for rank, phase in enumerate(
            sorted(range(length), key=lambda index: ab_heights[index], reverse=True),
            start=1,
        )
    }

    d = floor_gate - Fraction(10, length)
    cap = 1 - d
    f_values = tuple(h + d - z for h, z in zip(h_values, z_values, strict=True))
    active_ridge, active_f = _argmax(f_values, ridge_phases)

    sj_values = tuple((upper_gate - q_values[index]) / c_values[index] for index in suffix_indices)
    contact_phase, sj = max(zip(suffix_indices, sj_values, strict=True), key=lambda item: item[1])
    e_values = tuple(h + d - q - c * sj for h, q, c in zip(h_values, q_values, c_values, strict=True))
    ridge_family_count = sum(1 for phase in ridge_phases if e_values[phase] > 0)
    positive_ridge_count = sum(1 for phase in ridge_phases if f_values[phase] > 0)

    segment_length, segment_odd_count, segment_coefficient, segment_offset = _segment_affine(
        word,
        contact_phase,
        active_ridge,
    )
    two_power = 2**segment_length
    n_ab = int(ab_profile.fixed_points[active_ridge] * denominator)
    n_contact = int(profile.fixed_points[contact_phase] * denominator)
    if Fraction(n_ab, denominator) != ab_profile.fixed_points[active_ridge]:
        raise AssertionError("AB numerator is not integral")
    if Fraction(n_contact, denominator) != profile.fixed_points[contact_phase]:
        raise AssertionError("word numerator is not integral")
    n_active_via_transport = Fraction(segment_coefficient * n_contact + denominator * segment_offset, two_power)
    if n_active_via_transport.denominator != 1:
        raise AssertionError("transported active numerator is not integral")
    if int(n_active_via_transport) != int(profile.fixed_points[active_ridge] * denominator):
        raise AssertionError("segment transport mismatch")

    omega_sharp = two_power * ((20 * length * n_ab) - ((17 * length + 200) * m_numerator)) - (
        20 * length * ((segment_coefficient * n_contact) + (denominator * segment_offset))
    )
    if (omega_sharp > 0) != (active_f > 0):
        raise AssertionError("cleared sign disagrees with active F")

    ab_numerator_over_m = Fraction(n_ab, m_numerator)
    transported_contact = Fraction(segment_coefficient * n_contact, two_power * m_numerator)
    segment_offset_over_m = Fraction(denominator * segment_offset, two_power * m_numerator)
    transported_total = transported_contact + segment_offset_over_m
    contact_z = Fraction(n_contact, m_numerator)
    return OmegaComponentRecord(
        length=length,
        odd_steps=odd_steps,
        start=start,
        contact_phase=contact_phase,
        active_ridge=active_ridge,
        active_ridge_height_rank=height_ranks[active_ridge],
        segment_length=segment_length,
        segment_odd_count=segment_odd_count,
        segment_offset_bits=_int_log2(segment_offset),
        transport_log2=float(segment_odd_count * log2(3) - segment_length) if segment_length else 0.0,
        omega_scaled_n=float(active_f * length),
        omega_sharp_sign=1 if omega_sharp > 0 else (-1 if omega_sharp < 0 else 0),
        ab_numerator_over_m=float(ab_numerator_over_m),
        cap_over_m=float(cap),
        transported_contact_over_m=float(transported_contact),
        segment_offset_over_m=float(segment_offset_over_m),
        transported_total_over_m=float(transported_total),
        ab_minus_cap_over_m=float(ab_numerator_over_m - cap),
        contact_z_over_m=float(contact_z),
        contact_slack_over_m=float(contact_z - upper_gate),
        ridge_family_count=ridge_family_count,
        positive_ridge_count=positive_ridge_count,
        word=row["word"],
    )


def _score_positive_ridges(
    row: dict[str, str],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[OmegaRidgeComponentRecord, ...]:
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    cap_bits = int(row["cap_bits"])
    suffix_stop = length - deficit_cap
    if suffix_stop <= cap_bits:
        raise ValueError("suffix window is empty")

    profile = cyclic_cocycle_profile(word)
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_profile = cyclic_cocycle_profile(ab_word)
    denominator = profile.denominator
    ab_floor = ab_profile.floor_coordinate
    m_numerator = int(ab_floor * denominator)
    if profile.floor_coordinate < floor_gate * ab_floor:
        return ()
    suffix_indices = range(cap_bits, suffix_stop)
    suffix_min_x = min(profile.fixed_points[index] for index in suffix_indices)
    if suffix_min_x <= upper_gate * ab_floor:
        return ()

    start = int(row["start"])
    terminal = int(row["terminal"])
    endpoint_delta = terminal - start
    shadow = integer_shadow_values(start, word)
    multipliers = prefix_multipliers(word)
    alpha = Fraction(endpoint_delta, 1) / (1 - profile.linear_part) / ab_floor
    q_values = tuple(Fraction(value, 1) / ab_floor for value in shadow[:-1])
    c_values = multipliers[:-1]
    z_values = tuple(q + c * alpha for q, c in zip(q_values, c_values, strict=True))
    ab_heights = tuple(value - ab_floor for value in ab_profile.fixed_points)
    h_values = tuple(value / ab_floor for value in ab_heights)
    ridge_phases = _ridge_phases(ab_word, ab_heights)
    height_ranks = {
        phase: rank
        for rank, phase in enumerate(
            sorted(range(length), key=lambda index: ab_heights[index], reverse=True),
            start=1,
        )
    }
    d = floor_gate - Fraction(10, length)
    cap = 1 - d
    f_values = tuple(h + d - z for h, z in zip(h_values, z_values, strict=True))
    active_ridge, _active_f = _argmax(f_values, ridge_phases)
    sj_values = tuple((upper_gate - q_values[index]) / c_values[index] for index in suffix_indices)
    contact_phase, _sj = max(zip(suffix_indices, sj_values, strict=True), key=lambda item: item[1])
    n_contact = int(profile.fixed_points[contact_phase] * denominator)
    contact_z = Fraction(n_contact, m_numerator)

    records: list[OmegaRidgeComponentRecord] = []
    for ridge in sorted(phase for phase in ridge_phases if f_values[phase] > 0):
        segment_length, segment_odd_count, segment_coefficient, segment_offset = _segment_affine(
            word,
            contact_phase,
            ridge,
        )
        two_power = 2**segment_length
        n_ab = int(ab_profile.fixed_points[ridge] * denominator)
        transported_contact = Fraction(segment_coefficient * n_contact, two_power * m_numerator)
        segment_offset_over_m = Fraction(denominator * segment_offset, two_power * m_numerator)
        transported_total = transported_contact + segment_offset_over_m
        ab_numerator_over_m = Fraction(n_ab, m_numerator)
        records.append(
            OmegaRidgeComponentRecord(
                length=length,
                odd_steps=odd_steps,
                start=start,
                contact_phase=contact_phase,
                ridge=ridge,
                ridge_height_rank=height_ranks[ridge],
                is_max_ridge=int(ridge == active_ridge),
                segment_length=segment_length,
                segment_odd_count=segment_odd_count,
                transport_log2=float(segment_odd_count * log2(3) - segment_length) if segment_length else 0.0,
                omega_scaled_n=float(f_values[ridge] * length),
                ab_numerator_over_m=float(ab_numerator_over_m),
                cap_over_m=float(cap),
                transported_contact_over_m=float(transported_contact),
                segment_offset_over_m=float(segment_offset_over_m),
                transported_total_over_m=float(transported_total),
                ab_minus_cap_over_m=float(ab_numerator_over_m - cap),
                contact_z_over_m=float(contact_z),
                contact_slack_over_m=float(contact_z - upper_gate),
            )
        )
    return tuple(records)


def read_records(
    paths: tuple[Path, ...],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[OmegaComponentRecord, ...]:
    records: list[OmegaComponentRecord] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                record = _score_row(
                    row,
                    deficit_cap=deficit_cap,
                    floor_gate=floor_gate,
                    upper_gate=upper_gate,
                )
                if record is not None:
                    records.append(record)
    return tuple(records)


def write_records(path: Path, records: tuple[OmegaComponentRecord, ...]) -> None:
    fields = list(OmegaComponentRecord.__dataclass_fields__)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow([getattr(record, field) for field in fields])


def write_ridge_records(path: Path, records: tuple[OmegaRidgeComponentRecord, ...]) -> None:
    fields = list(OmegaRidgeComponentRecord.__dataclass_fields__)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow([getattr(record, field) for field in fields])


def read_ridge_records(
    paths: tuple[Path, ...],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[OmegaRidgeComponentRecord, ...]:
    records: list[OmegaRidgeComponentRecord] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                records.extend(
                    _score_positive_ridges(
                        row,
                        deficit_cap=deficit_cap,
                        floor_gate=floor_gate,
                        upper_gate=upper_gate,
                    )
                )
    return tuple(records)


def print_summary(records: tuple[OmegaComponentRecord, ...]) -> None:
    print("# L1B HSE Omega Component Audit")
    print()
    print(f"Records: `{len(records)}`")
    print()
    if not records:
        return
    print("## By Row")
    print()
    print(
        "| row | records | omega*n min/q50/q90 | active rank q50/q90/max | "
        "ell q50/q90 | o q50/q90 | log2 A q50/q90 | "
        "AB-cap q50 | transported contact q50 | offset q50 | contact slack q50 |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    row_keys = sorted({(record.length, record.odd_steps) for record in records})
    for row_key in row_keys:
        selected = [record for record in records if (record.length, record.odd_steps) == row_key]
        omega = [record.omega_scaled_n for record in selected]
        ranks = [float(record.active_ridge_height_rank) for record in selected]
        ell = [float(record.segment_length) for record in selected]
        odd = [float(record.segment_odd_count) for record in selected]
        transport = [record.transport_log2 for record in selected]
        ab_minus_cap = [record.ab_minus_cap_over_m for record in selected]
        transported_contact = [record.transported_contact_over_m for record in selected]
        offsets = [record.segment_offset_over_m for record in selected]
        contact_slack = [record.contact_slack_over_m for record in selected]
        print(
            f"| {row_key} | {len(selected)} | "
            f"{_fmt(min(omega))}/{_fmt(_quantile(omega, 0.5))}/{_fmt(_quantile(omega, 0.9))} | "
            f"{_fmt(_quantile(ranks, 0.5))}/{_fmt(_quantile(ranks, 0.9))}/{_fmt(max(ranks))} | "
            f"{_fmt(_quantile(ell, 0.5))}/{_fmt(_quantile(ell, 0.9))} | "
            f"{_fmt(_quantile(odd, 0.5))}/{_fmt(_quantile(odd, 0.9))} | "
            f"{_fmt(_quantile(transport, 0.5))}/{_fmt(_quantile(transport, 0.9))} | "
            f"{_fmt(_quantile(ab_minus_cap, 0.5))} | "
            f"{_fmt(_quantile(transported_contact, 0.5))} | "
            f"{_fmt(_quantile(offsets, 0.5))} | "
            f"{_fmt(_quantile(contact_slack, 0.5))} |"
        )
    print()
    print("## Active Ridge And Contact Phases")
    print()
    for row_key in row_keys:
        selected = [record for record in records if (record.length, record.odd_steps) == row_key]
        ridge_counts = Counter(record.active_ridge for record in selected)
        contact_counts = Counter(record.contact_phase for record in selected)
        print(f"- row {row_key} active ridges: `{ridge_counts.most_common(12)}`")
        print(f"- row {row_key} contacts: `{contact_counts.most_common(12)}`")
    print()
    print("## Weakest Positive Records")
    print()
    print(
        "| row | start | contact | ridge | rank | ell/o | omega*n | AB-cap | "
        "transport contact | offset | total transport | contact slack |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for record in sorted(records, key=lambda item: item.omega_scaled_n)[:12]:
        print(
            f"| ({record.length},{record.odd_steps}) | {record.start} | {record.contact_phase} | "
            f"{record.active_ridge} | {record.active_ridge_height_rank} | "
            f"{record.segment_length}/{record.segment_odd_count} | {_fmt(record.omega_scaled_n)} | "
            f"{_fmt(record.ab_minus_cap_over_m)} | {_fmt(record.transported_contact_over_m)} | "
            f"{_fmt(record.segment_offset_over_m)} | {_fmt(record.transported_total_over_m)} | "
            f"{_fmt(record.contact_slack_over_m)} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="+")
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=Fraction, default=Fraction(3, 20))
    parser.add_argument("--upper-gate", type=Fraction, default=Fraction(1, 4))
    parser.add_argument("--record-csv", type=Path)
    parser.add_argument("--ridge-csv", type=Path)
    args = parser.parse_args()
    records = read_records(
        tuple(args.csv),
        deficit_cap=args.deficit_cap,
        floor_gate=args.floor_gate,
        upper_gate=args.upper_gate,
    )
    print_summary(records)
    if args.record_csv is not None:
        write_records(args.record_csv, records)
    if args.ridge_csv is not None:
        ridge_records = read_ridge_records(
            tuple(args.csv),
            deficit_cap=args.deficit_cap,
            floor_gate=args.floor_gate,
            upper_gate=args.upper_gate,
        )
        write_ridge_records(args.ridge_csv, ridge_records)


if __name__ == "__main__":
    main()
