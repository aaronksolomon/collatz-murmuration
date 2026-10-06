"""Audit ridge-forcing Green decompositions for L1B HSE records."""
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
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_high_suffix_escape import integer_shadow_values, parse_word, prefix_multipliers


@dataclass(frozen=True)
class RidgeForcingRecord:
    """One record-level ridge-forcing summary."""

    length: int
    odd_steps: int
    start: int
    max_ridge: int
    max_ridge_rank: int
    max_psi_scaled_n: float
    min_psi_scaled_n: float
    positive_psi_count: int
    positive_b_count: int
    negative_b_count: int
    max_reconstruction_residual: int
    top_positive_contribution: float
    top_negative_contribution: float
    greedy_unmatched_negative: float
    greedy_positive_surplus: float
    word: str


@dataclass(frozen=True)
class RidgeForcingTermRecord:
    """One weighted forcing term for a record's maximizing ridge."""

    length: int
    odd_steps: int
    start: int
    target_ridge: int
    source_ridge: int
    source_next_ridge: int
    source_gap: int
    source_odd_count: int
    source_segment: str
    source_b_sign: int
    source_b_scaled: float
    weight_log2: float
    contribution_scaled_n: float
    source_psi_scaled_n: float
    next_psi_scaled_n: float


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


def _cyclic_length(start: int, stop: int, length: int) -> int:
    return (stop - start) % length


def _cyclic_odd_count(word: tuple[int, ...], start: int, stop: int) -> int:
    return sum(_segment_word(word, start, stop))


def _int_log2(value: int) -> float:
    if value == 0:
        return float("-inf")
    value = abs(value)
    shift = max(0, value.bit_length() - 53)
    return shift + log2(value >> shift)


def _score_row(
    row: dict[str, str],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
    terms_per_record: int,
) -> tuple[RidgeForcingRecord | None, tuple[RidgeForcingTermRecord, ...]]:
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
        return None, ()
    suffix_indices = range(cap_bits, suffix_stop)
    suffix_min_x = min(profile.fixed_points[index] for index in suffix_indices)
    if suffix_min_x <= upper_gate * ab_floor:
        return None, ()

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
    height_ranks = {
        phase: rank
        for rank, phase in enumerate(
            sorted(range(n), key=lambda index: ab_heights[index], reverse=True),
            start=1,
        )
    }
    ab_nums = tuple(int(value * d_big) for value in ab_profile.fixed_points)
    word_nums = tuple(int(value * d_big) for value in profile.fixed_points)
    psi = tuple(20 * n * (ab_nums[phase] - word_nums[phase]) - (17 * n + 200) * m_num for phase in ridges)
    max_k, max_psi = max(enumerate(psi), key=lambda item: item[1])
    min_psi = min(psi)

    b_values: list[int] = []
    gaps: list[int] = []
    p_values: list[int] = []
    segments: list[str] = []
    for idx, ridge in enumerate(ridges):
        next_ridge = ridges[(idx + 1) % len(ridges)]
        segment = _segment_word(word, ridge, next_ridge)
        g = len(segment)
        p = sum(segment)
        b_value = (2**g) * psi[(idx + 1) % len(ridges)] - (3**p) * psi[idx]
        b_values.append(b_value)
        gaps.append(g)
        p_values.append(p)
        segments.append("".join(str(bit) for bit in segment))

    contributions: list[tuple[int, int, int, float, int]] = []
    residuals: list[int] = []
    for target_idx, target_ridge in enumerate(ridges):
        total = 0
        for source_idx, b_value in enumerate(b_values):
            source_next = ridges[(source_idx + 1) % len(ridges)]
            path_len = _cyclic_length(source_next, target_ridge, n)
            path_odd = _cyclic_odd_count(word, source_next, target_ridge)
            exponent_two = n - gaps[source_idx] - path_len
            if exponent_two < 0:
                raise AssertionError("negative power in ridge Green weight")
            weight = (2**exponent_two) * (3**path_odd)
            term = weight * b_value
            total += term
            if target_idx == max_k:
                weight_log2 = exponent_two + path_odd * log2(3)
                contributions.append((source_idx, b_value, term, weight_log2, weight))
        residuals.append(total - d_big * psi[target_idx])
    max_residual = max(abs(value) for value in residuals)

    positive_terms = sorted((term for *_prefix, term, _wl, _w in contributions if term > 0), reverse=True)
    negative_terms = sorted((-term for *_prefix, term, _wl, _w in contributions if term < 0), reverse=True)
    surplus = sum(positive_terms)
    unmatched = 0
    for neg in negative_terms:
        if surplus >= neg:
            surplus -= neg
        else:
            unmatched += neg - surplus
            surplus = 0
    scale = d_big * 20 * m_num
    term_records: list[RidgeForcingTermRecord] = []
    sorted_terms = sorted(contributions, key=lambda item: abs(item[2]), reverse=True)[:terms_per_record]
    target_ridge = ridges[max_k]
    for source_idx, b_value, term, weight_log2, _weight in sorted_terms:
        term_records.append(
            RidgeForcingTermRecord(
                length=n,
                odd_steps=u,
                start=start,
                target_ridge=target_ridge,
                source_ridge=ridges[source_idx],
                source_next_ridge=ridges[(source_idx + 1) % len(ridges)],
                source_gap=gaps[source_idx],
                source_odd_count=p_values[source_idx],
                source_segment=segments[source_idx],
                source_b_sign=1 if b_value > 0 else (-1 if b_value < 0 else 0),
                source_b_scaled=float(Fraction(b_value, 20 * m_num)),
                weight_log2=weight_log2,
                contribution_scaled_n=float(Fraction(term, scale)),
                source_psi_scaled_n=float(Fraction(psi[source_idx], 20 * m_num)),
                next_psi_scaled_n=float(Fraction(psi[(source_idx + 1) % len(ridges)], 20 * m_num)),
            )
        )

    record = RidgeForcingRecord(
        length=n,
        odd_steps=u,
        start=start,
        max_ridge=target_ridge,
        max_ridge_rank=height_ranks[target_ridge],
        max_psi_scaled_n=float(Fraction(max_psi, 20 * m_num)),
        min_psi_scaled_n=float(Fraction(min_psi, 20 * m_num)),
        positive_psi_count=sum(1 for value in psi if value > 0),
        positive_b_count=sum(1 for value in b_values if value > 0),
        negative_b_count=sum(1 for value in b_values if value < 0),
        max_reconstruction_residual=max_residual,
        top_positive_contribution=float(Fraction(positive_terms[0], scale)) if positive_terms else 0.0,
        top_negative_contribution=float(Fraction(negative_terms[0], scale)) if negative_terms else 0.0,
        greedy_unmatched_negative=float(Fraction(unmatched, scale)),
        greedy_positive_surplus=float(Fraction(surplus, scale)),
        word=row["word"],
    )
    return record, tuple(term_records)


def read_records(
    paths: tuple[Path, ...],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
    terms_per_record: int,
) -> tuple[tuple[RidgeForcingRecord, ...], tuple[RidgeForcingTermRecord, ...]]:
    records: list[RidgeForcingRecord] = []
    terms: list[RidgeForcingTermRecord] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                record, term_records = _score_row(
                    row,
                    deficit_cap=deficit_cap,
                    floor_gate=floor_gate,
                    upper_gate=upper_gate,
                    terms_per_record=terms_per_record,
                )
                if record is not None:
                    records.append(record)
                    terms.extend(term_records)
    return tuple(records), tuple(terms)


def _write_csv(path: Path, records: tuple[object, ...], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow([getattr(record, field) for field in fields])


def print_summary(records: tuple[RidgeForcingRecord, ...], terms: tuple[RidgeForcingTermRecord, ...]) -> None:
    print("# L1B HSE Ridge-Forcing Audit")
    print()
    print(f"Records: `{len(records)}`")
    print(f"Stored decomposition terms: `{len(terms)}`")
    print()
    if not records:
        return
    print("## Global Checks")
    print()
    print(f"max reconstruction residual: `{max(record.max_reconstruction_residual for record in records)}`")
    unmatched_records = sum(1 for record in records if record.greedy_unmatched_negative > 0)
    print(f"records with greedy unmatched negative: `{unmatched_records}`")
    print()
    print("## By Row")
    print()
    print(
        "| row | records | max Psi*n min/q50/q90 | positive Psi q50/q90 | "
        "B +/- q50 | top pos/neg contribution q50 | greedy surplus min/q50 | max residual |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row_key in sorted({(record.length, record.odd_steps) for record in records}):
        selected = [record for record in records if (record.length, record.odd_steps) == row_key]
        max_psi = [record.max_psi_scaled_n for record in selected]
        pos_psi = [float(record.positive_psi_count) for record in selected]
        pos_b = [float(record.positive_b_count) for record in selected]
        neg_b = [float(record.negative_b_count) for record in selected]
        top_pos = [record.top_positive_contribution for record in selected]
        top_neg = [record.top_negative_contribution for record in selected]
        surplus = [record.greedy_positive_surplus for record in selected]
        print(
            f"| {row_key} | {len(selected)} | "
            f"{_fmt(min(max_psi))}/{_fmt(_quantile(max_psi, 0.5))}/{_fmt(_quantile(max_psi, 0.9))} | "
            f"{_fmt(_quantile(pos_psi, 0.5))}/{_fmt(_quantile(pos_psi, 0.9))} | "
            f"{_fmt(_quantile(pos_b, 0.5))}/{_fmt(_quantile(neg_b, 0.5))} | "
            f"{_fmt(_quantile(top_pos, 0.5))}/{_fmt(_quantile(top_neg, 0.5))} | "
            f"{_fmt(min(surplus))}/{_fmt(_quantile(surplus, 0.5))} | "
            f"{max(record.max_reconstruction_residual for record in selected)} |"
        )
    print()
    print("## Weakest Records")
    print()
    print("| row | start | ridge | rank | max Psi*n | +Psi | +/-B | top pos | top neg | surplus | unmatched |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for record in sorted(records, key=lambda item: item.max_psi_scaled_n)[:16]:
        print(
            f"| ({record.length},{record.odd_steps}) | {record.start} | {record.max_ridge} | "
            f"{record.max_ridge_rank} | {_fmt(record.max_psi_scaled_n)} | {record.positive_psi_count} | "
            f"{record.positive_b_count}/{record.negative_b_count} | "
            f"{_fmt(record.top_positive_contribution)} | {_fmt(record.top_negative_contribution)} | "
            f"{_fmt(record.greedy_positive_surplus)} | {_fmt(record.greedy_unmatched_negative)} |"
        )
    print()
    print("## Top Source Segments In Stored Decompositions")
    print()
    counts = Counter(term.source_segment for term in terms)
    print(f"`{counts.most_common(16)}`")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="+")
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=Fraction, default=Fraction(3, 20))
    parser.add_argument("--upper-gate", type=Fraction, default=Fraction(1, 4))
    parser.add_argument("--terms-per-record", type=int, default=12)
    parser.add_argument("--record-csv", type=Path)
    parser.add_argument("--term-csv", type=Path)
    args = parser.parse_args()
    records, terms = read_records(
        tuple(args.csv),
        deficit_cap=args.deficit_cap,
        floor_gate=args.floor_gate,
        upper_gate=args.upper_gate,
        terms_per_record=args.terms_per_record,
    )
    print_summary(records, terms)
    if args.record_csv is not None:
        _write_csv(args.record_csv, records, list(RidgeForcingRecord.__dataclass_fields__))
    if args.term_csv is not None:
        _write_csv(args.term_csv, terms, list(RidgeForcingTermRecord.__dataclass_fields__))


if __name__ == "__main__":
    main()
