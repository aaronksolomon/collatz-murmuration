"""Audit component-level ridge forcing certificates for L1B HSE records."""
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
from tools.probe_l1b_hse_block_certificates import BAD_MOTIFS


@dataclass(frozen=True)
class ComponentRecord:
    """One record-level component certificate summary."""

    length: int
    odd_steps: int
    start: int
    ridge_count: int
    bad_motif_count: int
    component_count: int
    complement_count: int
    component_certificate_found: int
    min_component_scaled: float
    min_complement_scaled: float
    max_component_length: int
    max_absorber_length: int
    motif_00_11_count: int
    motif_00_11_bad_count: int
    motif_00_11_min_pair_scaled: float
    max_psi_scaled_n: float
    word: str


@dataclass(frozen=True)
class ComponentDetail:
    """One connected bad-motif absorber component or complement."""

    length: int
    odd_steps: int
    start: int
    kind: str
    begin: int
    stop: int
    block_length: int
    forcing_scaled: float
    motifs: str
    segments: str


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


def _prefixes(values: list[int]) -> list[int]:
    result = [0]
    for value in values:
        result.append(result[-1] + value)
    return result


def _block_forcing(
    psi_ext: list[int],
    gap_prefix: list[int],
    odd_prefix: list[int],
    start: int,
    stop_exclusive: int,
) -> int:
    length_sum = gap_prefix[stop_exclusive] - gap_prefix[start]
    odd_sum = odd_prefix[stop_exclusive] - odd_prefix[start]
    return (2**length_sum) * psi_ext[stop_exclusive] - (3**odd_sum) * psi_ext[start]


def _cyclic_components(intervals: list[tuple[int, int, str]], size: int) -> list[tuple[int, int, tuple[str, ...]]]:
    """Merge half-open cyclic intervals after cutting away a gap not covered by any interval."""
    if not intervals:
        return []
    covered = [False] * size
    for begin, stop, _label in intervals:
        for pos in range(begin, stop):
            covered[pos % size] = True
    cut = next((idx for idx, is_covered in enumerate(covered) if not is_covered), None)
    if cut is None:
        return [(0, size, tuple(label for *_pair, label in intervals))]

    linear: list[tuple[int, int, str]] = []
    for begin, stop, label in intervals:
        begin_rel = (begin - cut) % size
        stop_rel = begin_rel + (stop - begin)
        linear.append((begin_rel, stop_rel, label))
    linear.sort()

    merged: list[tuple[int, int, list[str]]] = []
    for begin, stop, label in linear:
        if not merged or begin > merged[-1][1]:
            merged.append((begin, stop, [label]))
        else:
            old_begin, old_stop, labels = merged[-1]
            labels.append(label)
            merged[-1] = (old_begin, max(old_stop, stop), labels)
    return [((begin + cut) % size, (stop + cut) % size, tuple(labels)) for begin, stop, labels in merged]


def _complements(components: list[tuple[int, int, tuple[str, ...]]], size: int) -> list[tuple[int, int]]:
    if not components:
        return [(0, size)]
    ordered = sorted(components, key=lambda item: item[0])
    if len(ordered) == 1 and ordered[0][0] == 0 and ordered[0][1] == size:
        return []
    result: list[tuple[int, int]] = []
    for idx, (_begin, stop, _labels) in enumerate(ordered):
        next_begin = ordered[(idx + 1) % len(ordered)][0]
        gap_len = (next_begin - stop) % size
        if gap_len:
            result.append((stop, stop + gap_len))
    return result


def _score_row(
    row: dict[str, str],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[ComponentRecord | None, tuple[ComponentDetail, ...]]:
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
    suffix_min_x = min(profile.fixed_points[index] for index in range(cap_bits, suffix_stop))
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

    size = len(ridges)
    psi_ext = [psi[index % size] for index in range(2 * size + 1)]
    gap_prefix = _prefixes([gaps[index % size] for index in range(2 * size)])
    odd_prefix = _prefixes([odds[index % size] for index in range(2 * size)])
    scale = 20 * m_num

    intervals: list[tuple[int, int, str]] = []
    bad_motifs = 0
    max_absorber = 0
    motif_00_11_count = 0
    motif_00_11_bad = 0
    motif_00_11_pair_values: list[int] = []
    for index in range(size):
        motif_pair = (segments[index], segments[(index + 1) % size])
        pair_forcing = _block_forcing(psi_ext, gap_prefix, odd_prefix, index, index + 2)
        if motif_pair == ("00", "11"):
            motif_00_11_count += 1
            motif_00_11_pair_values.append(pair_forcing)
            if pair_forcing < 0:
                motif_00_11_bad += 1
        if motif_pair not in BAD_MOTIFS:
            continue
        bad_motifs += 1
        absorber_length = 0
        for block_len in range(2, size + 1):
            forcing = _block_forcing(psi_ext, gap_prefix, odd_prefix, index, index + block_len)
            if forcing > 0:
                absorber_length = block_len
                break
        if absorber_length == 0:
            intervals.append((index, index + size, f"{motif_pair[0]}->{motif_pair[1]}:unabsorbed"))
        else:
            intervals.append((index, index + absorber_length, f"{motif_pair[0]}->{motif_pair[1]}"))
            max_absorber = max(max_absorber, absorber_length)

    components = _cyclic_components(intervals, size)
    complements = _complements(components, size)
    details: list[ComponentDetail] = []
    component_values: list[int] = []
    complement_values: list[int] = []
    max_component_length = 0
    for begin, stop, labels in components:
        block_len = (stop - begin) % size or size
        forcing = _block_forcing(psi_ext, gap_prefix, odd_prefix, begin, begin + block_len)
        component_values.append(forcing)
        max_component_length = max(max_component_length, block_len)
        details.append(
            ComponentDetail(
                length=n,
                odd_steps=u,
                start=start,
                kind="component",
                begin=begin,
                stop=(begin + block_len) % size,
                block_length=block_len,
                forcing_scaled=float(Fraction(forcing, scale)),
                motifs=";".join(labels),
                segments=",".join(segments[(begin + offset) % size] for offset in range(block_len)),
            )
        )
    for begin, stop in complements:
        block_len = stop - begin
        forcing = _block_forcing(psi_ext, gap_prefix, odd_prefix, begin, stop)
        complement_values.append(forcing)
        details.append(
            ComponentDetail(
                length=n,
                odd_steps=u,
                start=start,
                kind="complement",
                begin=begin,
                stop=stop % size,
                block_length=block_len,
                forcing_scaled=float(Fraction(forcing, scale)),
                motifs="",
                segments=",".join(segments[(begin + offset) % size] for offset in range(block_len)),
            )
        )

    component_ok = all(value >= 0 for value in component_values) and all(value >= 0 for value in complement_values)
    min_component = min(component_values) if component_values else 0
    min_complement = min(complement_values) if complement_values else 0
    min_0011 = min(motif_00_11_pair_values) if motif_00_11_pair_values else 0
    return (
        ComponentRecord(
            length=n,
            odd_steps=u,
            start=start,
            ridge_count=size,
            bad_motif_count=bad_motifs,
            component_count=len(components),
            complement_count=len(complements),
            component_certificate_found=int(component_ok),
            min_component_scaled=float(Fraction(min_component, scale)),
            min_complement_scaled=float(Fraction(min_complement, scale)),
            max_component_length=max_component_length,
            max_absorber_length=max_absorber,
            motif_00_11_count=motif_00_11_count,
            motif_00_11_bad_count=motif_00_11_bad,
            motif_00_11_min_pair_scaled=float(Fraction(min_0011, scale)) if motif_00_11_pair_values else float("nan"),
            max_psi_scaled_n=float(Fraction(max(psi), scale)),
            word=row["word"],
        ),
        tuple(details),
    )


def read_records(
    paths: tuple[Path, ...],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[tuple[ComponentRecord, ...], tuple[ComponentDetail, ...]]:
    records: list[ComponentRecord] = []
    details: list[ComponentDetail] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                record, row_details = _score_row(
                    row,
                    deficit_cap=deficit_cap,
                    floor_gate=floor_gate,
                    upper_gate=upper_gate,
                )
                if record is not None:
                    records.append(record)
                    details.extend(row_details)
    return tuple(records), tuple(details)


def _write_csv(path: Path, records: tuple[object, ...], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow([getattr(record, field) for field in fields])


def print_summary(records: tuple[ComponentRecord, ...], details: tuple[ComponentDetail, ...]) -> None:
    print("# L1B HSE Component Certificate Audit")
    print()
    print(f"Records: `{len(records)}`")
    print(f"Component/complement rows: `{len(details)}`")
    print()
    if not records:
        return
    print("## Global Checks")
    print()
    component_failures = sum(1 for record in records if not record.component_certificate_found)
    print(f"records without component certificate: `{component_failures}`")
    print(f"`00->11` motif instances: `{sum(record.motif_00_11_count for record in records)}`")
    print(f"`00->11` negative pair instances: `{sum(record.motif_00_11_bad_count for record in records)}`")
    print()
    print("## By Row")
    print()
    print(
        "| row | records | cert fail | components q50/q90/max | max comp len q50/q90/max | "
        "min comp q50/min | min complement q50/min | 00->11 count/bad |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row_key in sorted({(record.length, record.odd_steps) for record in records}):
        selected = [record for record in records if (record.length, record.odd_steps) == row_key]
        component_counts = [float(record.component_count) for record in selected]
        max_lengths = [float(record.max_component_length) for record in selected]
        component_mins = [record.min_component_scaled for record in selected]
        complement_mins = [record.min_complement_scaled for record in selected]
        cert_failures = sum(1 for record in selected if not record.component_certificate_found)
        component_profile = (
            f"{_fmt(_quantile(component_counts, 0.5))}/"
            f"{_fmt(_quantile(component_counts, 0.9))}/"
            f"{_fmt(max(component_counts))}"
        )
        print(
            f"| {row_key} | {len(selected)} | {cert_failures} | "
            f"{component_profile} | "
            f"{_fmt(_quantile(max_lengths, 0.5))}/{_fmt(_quantile(max_lengths, 0.9))}/{_fmt(max(max_lengths))} | "
            f"{_fmt(_quantile(component_mins, 0.5))}/{_fmt(min(component_mins))} | "
            f"{_fmt(_quantile(complement_mins, 0.5))}/{_fmt(min(complement_mins))} | "
            f"{sum(record.motif_00_11_count for record in selected)}/"
            f"{sum(record.motif_00_11_bad_count for record in selected)} |"
        )
    print()
    print("## Component Detail Counts")
    print()
    print(f"`{Counter(detail.kind for detail in details).most_common()}`")
    print()
    print("## Weakest Rows")
    print()
    print("| row | start | max Psi*n | cert | comps | max len | min comp | min complement | 00->11 bad |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for record in sorted(records, key=lambda item: min(item.min_component_scaled, item.min_complement_scaled))[:16]:
        print(
            f"| ({record.length},{record.odd_steps}) | {record.start} | {_fmt(record.max_psi_scaled_n)} | "
            f"{record.component_certificate_found} | {record.component_count} | {record.max_component_length} | "
            f"{_fmt(record.min_component_scaled)} | {_fmt(record.min_complement_scaled)} | "
            f"{record.motif_00_11_bad_count} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="+")
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=Fraction, default=Fraction(3, 20))
    parser.add_argument("--upper-gate", type=Fraction, default=Fraction(1, 4))
    parser.add_argument("--record-csv", type=Path)
    parser.add_argument("--detail-csv", type=Path)
    args = parser.parse_args()
    records, details = read_records(
        tuple(args.csv),
        deficit_cap=args.deficit_cap,
        floor_gate=args.floor_gate,
        upper_gate=args.upper_gate,
    )
    print_summary(records, details)
    if args.record_csv is not None:
        _write_csv(args.record_csv, records, list(ComponentRecord.__dataclass_fields__))
    if args.detail_csv is not None:
        _write_csv(args.detail_csv, details, list(ComponentDetail.__dataclass_fields__))


if __name__ == "__main__":
    main()
